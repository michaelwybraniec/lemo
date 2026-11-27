"""UpdateService — content-hash inventory vs pinned release tags (007)."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

from lemo.domain.ops.models import LocalModification, ReleaseManifest, UpdatePreview

HASH_ALG = "sha256"


def file_content_hash(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 64), b""):
            h.update(chunk)
    return f"{HASH_ALG}:{h.hexdigest()}"


class UpdateService:
    def __init__(self, *, releases_dir: str | Path | None = None) -> None:
        from lemo.application.retrieval.paths import ASSISTANT_ROOT

        self.releases_dir = Path(releases_dir) if releases_dir else (
            ASSISTANT_ROOT / "data" / "releases"
        )

    def load_manifest(self, tag: str) -> ReleaseManifest | None:
        # sanitize tag for filename
        safe = tag.replace("/", "_")
        path = self.releases_dir / f"{safe}.json"
        if not path.is_file():
            return None
        return ReleaseManifest.from_dict(json.loads(path.read_text(encoding="utf-8")))

    def inventory(
        self, framework_root: str | Path, manifest: ReleaseManifest
    ) -> list[LocalModification]:
        root = Path(framework_root)
        upstream = {e.path: e.content_hash for e in manifest.entries}
        local: dict[str, str] = {}
        if root.is_dir():
            for path in root.rglob("*"):
                if not path.is_file():
                    continue
                rel = path.relative_to(root).as_posix()
                if rel.startswith(".git/"):
                    continue
                local[rel] = file_content_hash(path)

        mods: list[LocalModification] = []
        for path, uh in upstream.items():
            if path not in local:
                mods.append(
                    LocalModification(
                        path=path,
                        change_type="deleted",
                        content_hash_upstream=uh,
                    )
                )
            elif local[path] != uh:
                mods.append(
                    LocalModification(
                        path=path,
                        change_type="modified",
                        content_hash_local=local[path],
                        content_hash_upstream=uh,
                    )
                )
        for path, lh in local.items():
            if path not in upstream:
                mods.append(
                    LocalModification(
                        path=path,
                        change_type="added",
                        content_hash_local=lh,
                    )
                )
        mods.sort(key=lambda m: m.path)
        return mods

    def preview(
        self,
        *,
        from_tag: str,
        to_tag: str,
        framework_root: str | Path | None = None,
    ) -> UpdatePreview:
        """Tags-only channel — never applies overwrite; always requires confirmation."""
        mods: list[LocalModification] = []
        manifest = self.load_manifest(from_tag) or self.load_manifest(to_tag)
        if manifest is not None and framework_root is not None:
            mods = self.inventory(framework_root, manifest)
        return UpdatePreview(
            from_tag=from_tag,
            to_tag=to_tag,
            modifications=mods,
            requires_confirmation=True,
            backup_suggested=bool(mods),
        )

    def apply_forbidden_without_confirm(self) -> dict[str, str]:
        return {
            "code": "confirmation_required",
            "message": "Update never silent-overwrites; pass explicit confirm after preview",
        }

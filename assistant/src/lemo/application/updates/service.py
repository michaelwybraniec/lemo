"""UpdateService — stub; content-hash inventory filled in AWP 7.3."""

from __future__ import annotations

from pathlib import Path

from lemo.domain.ops.models import LocalModification, ReleaseManifest, UpdatePreview


class UpdateService:
    def __init__(self, *, releases_dir: str | Path | None = None) -> None:
        from lemo.application.retrieval.paths import ASSISTANT_ROOT

        self.releases_dir = Path(releases_dir) if releases_dir else (
            ASSISTANT_ROOT / "data" / "releases"
        )

    def load_manifest(self, tag: str) -> ReleaseManifest | None:
        path = self.releases_dir / f"{tag}.json"
        if not path.is_file():
            return None
        import json

        return ReleaseManifest.from_dict(json.loads(path.read_text(encoding="utf-8")))

    def inventory(
        self, framework_root: str | Path, manifest: ReleaseManifest
    ) -> list[LocalModification]:
        # Full implementation in 7.3 — stub returns empty (no false mods).
        _ = (framework_root, manifest)
        return []

    def preview(self, *, from_tag: str, to_tag: str) -> UpdatePreview:
        mods: list[LocalModification] = []
        return UpdatePreview(
            from_tag=from_tag,
            to_tag=to_tag,
            modifications=mods,
            requires_confirmation=True,
            backup_suggested=bool(mods),
        )

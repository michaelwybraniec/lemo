"""Thin allowlisted reads under a local repo_path (008)."""

from __future__ import annotations

from pathlib import Path

from lemo.domain.deliverables.refuse import (
    REPO_PATH_FORBIDDEN,
    REPO_PATH_MISSING,
    refuse_payload,
)
from lemo.domain.repo_evidence.models import LocalEvidenceRef, RepoEvidenceBundle

# Root-only basenames (case-insensitive match against resolved root children)
_ALLOWLIST: dict[str, str] = {
    "readme": "readme",
    "readme.md": "readme",
    "package.json": "manifest",
    "pyproject.toml": "manifest",
    "cargo.toml": "manifest",
    "go.mod": "manifest",
    "composer.json": "manifest",
    "nuxt.config.ts": "config",
    "nuxt.config.js": "config",
    "nuxt.config.mjs": "config",
    "next.config.js": "config",
    "next.config.mjs": "config",
    "next.config.ts": "config",
    "dockerfile": "config",
    "docker-compose.yml": "config",
    "docker-compose.yaml": "config",
    "compose.yml": "config",
    "compose.yaml": "config",
}

_EXCERPT_MAX = 4000  # keep package.json parseable for 8.7 gap synthesis


class RepoEvidenceService:
    def collect(self, repo_path: str) -> tuple[RepoEvidenceBundle | None, dict | None]:
        """Return (bundle, None) or (None, refuse_payload)."""
        raw = (repo_path or "").strip()
        if not raw:
            return None, refuse_payload(
                code=REPO_PATH_MISSING,
                message="options.repo_path is required and must be an absolute directory",
            )
        path = Path(raw)
        if not path.is_absolute():
            return None, refuse_payload(
                code=REPO_PATH_MISSING,
                message="options.repo_path must be an absolute directory path",
            )
        try:
            resolved = path.resolve(strict=False)
        except OSError as exc:
            return None, refuse_payload(
                code=REPO_PATH_MISSING,
                message=f"Cannot resolve repo_path: {exc}",
            )
        if not resolved.is_dir():
            return None, refuse_payload(
                code=REPO_PATH_MISSING,
                message=f"repo_path is not a directory: {resolved}",
            )

        bundle = RepoEvidenceBundle(
            repo_path=str(resolved),
            files_considered=sorted(set(_ALLOWLIST.keys())),
        )

        try:
            children = list(resolved.iterdir())
        except OSError as exc:
            bundle.errors.append(f"listdir: {exc}")
            return bundle, None

        for child in children:
            if not child.is_file():
                # Symlink to file outside root → forbidden
                if child.is_symlink():
                    try:
                        target = child.resolve()
                    except OSError:
                        return None, refuse_payload(
                            code=REPO_PATH_FORBIDDEN,
                            message=f"Cannot resolve symlink: {child.name}",
                        )
                    if not self._is_under(target, resolved):
                        return None, refuse_payload(
                            code=REPO_PATH_FORBIDDEN,
                            message=f"Symlink escape outside repo_path: {child.name}",
                        )
                continue

            key = child.name.lower()
            kind = _ALLOWLIST.get(key)
            if kind is None:
                continue
            # File that is a symlink escaping root
            if child.is_symlink():
                try:
                    target = child.resolve()
                except OSError:
                    return None, refuse_payload(
                        code=REPO_PATH_FORBIDDEN,
                        message=f"Cannot resolve symlink: {child.name}",
                    )
                if not self._is_under(target, resolved):
                    return None, refuse_payload(
                        code=REPO_PATH_FORBIDDEN,
                        message=f"Symlink escape outside repo_path: {child.name}",
                    )

            try:
                text = child.read_text(encoding="utf-8", errors="replace")
            except OSError as exc:
                bundle.errors.append(f"{child.name}: {exc}")
                continue
            excerpt = text[:_EXCERPT_MAX]
            if len(text) > _EXCERPT_MAX:
                excerpt += "…"
            bundle.evidence.append(
                LocalEvidenceRef(
                    path=child.name,
                    kind=kind,
                    absolute_path=str(child),
                    excerpt=excerpt,
                    note=f"Allowlisted {kind} at repo root",
                )
            )

        return bundle, None

    @staticmethod
    def _is_under(path: Path, root: Path) -> bool:
        try:
            path.relative_to(root)
            return True
        except ValueError:
            return False

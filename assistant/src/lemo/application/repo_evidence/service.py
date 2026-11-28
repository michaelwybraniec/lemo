"""Allowlisted reads under a local repo_path (008 + 009 depth ≤ 2)."""

from __future__ import annotations

from pathlib import Path

from lemo.domain.deliverables.refuse import (
    REPO_PATH_FORBIDDEN,
    REPO_PATH_MISSING,
    refuse_payload,
)
from lemo.domain.repo_evidence.models import LocalEvidenceRef, RepoEvidenceBundle

# Basenames (case-insensitive) — matched at relative depth 0..2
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

_SKIP_DIRS = frozenset(
    {
        ".git",
        "node_modules",
        ".venv",
        "venv",
        "__pycache__",
        ".tox",
        "dist",
        "build",
        ".cursor",
        ".pytest_cache",
        ".mypy_cache",
        ".ruff_cache",
        "coverage",
        "htmlcov",
        # Product assessment must not treat the Lemo knowledge tree as customer evidence
        "framework",
    }
)

_MAX_DEPTH = 2
_EXCERPT_MAX = 4000  # keep package.json parseable for gap synthesis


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

        refuse = self._walk(resolved, resolved, depth=0, bundle=bundle)
        if refuse is not None:
            return None, refuse
        return bundle, None

    def _walk(
        self,
        root: Path,
        current: Path,
        *,
        depth: int,
        bundle: RepoEvidenceBundle,
    ) -> dict | None:
        try:
            children = list(current.iterdir())
        except OSError as exc:
            bundle.errors.append(f"listdir {current}: {exc}")
            return None

        for child in children:
            if child.is_symlink():
                try:
                    target = child.resolve()
                except OSError:
                    return refuse_payload(
                        code=REPO_PATH_FORBIDDEN,
                        message=f"Cannot resolve symlink: {child}",
                    )
                if not self._is_under(target, root):
                    return refuse_payload(
                        code=REPO_PATH_FORBIDDEN,
                        message=f"Symlink escape outside repo_path: {child.name}",
                    )

            if child.is_dir() and not child.is_symlink():
                name = child.name
                if name in _SKIP_DIRS or name.startswith("."):
                    continue
                if depth + 1 <= _MAX_DEPTH:
                    refuse = self._walk(root, child, depth=depth + 1, bundle=bundle)
                    if refuse is not None:
                        return refuse
                continue

            if not child.is_file():
                continue

            key = child.name.lower()
            kind = _ALLOWLIST.get(key)
            if kind is None:
                continue

            try:
                text = child.read_text(encoding="utf-8", errors="replace")
            except OSError as exc:
                bundle.errors.append(f"{child}: {exc}")
                continue
            excerpt = text[:_EXCERPT_MAX]
            if len(text) > _EXCERPT_MAX:
                excerpt += "…"
            rel = child.relative_to(root).as_posix()
            bundle.evidence.append(
                LocalEvidenceRef(
                    path=rel,
                    kind=kind,
                    absolute_path=str(child),
                    excerpt=excerpt,
                    note=f"Allowlisted {kind} at depth {depth}: {rel}",
                )
            )
        return None

    @staticmethod
    def _is_under(path: Path, root: Path) -> bool:
        try:
            path.relative_to(root)
            return True
        except ValueError:
            return False

"""Resolve assistant-owned index root."""

from __future__ import annotations

from pathlib import Path

# assistant/ is parent of src/
ASSISTANT_ROOT = Path(__file__).resolve().parents[4]  # lemo/application/retrieval → assistant
DEFAULT_INDEX_ROOT = ASSISTANT_ROOT / "data" / "index"


def index_root(override: str | None = None) -> Path:
    return Path(override).resolve() if override else DEFAULT_INDEX_ROOT

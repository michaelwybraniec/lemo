"""Curated capability matrix JSON store."""

from __future__ import annotations

import json
from pathlib import Path

from lemo.application.retrieval.paths import ASSISTANT_ROOT
from lemo.domain.capabilities.models import CapabilityDescriptor

DEFAULT_MATRIX = ASSISTANT_ROOT / "data" / "capabilities" / "matrix.json"


class CapabilitiesJsonStore:
    def __init__(self, path: str | Path | None = None) -> None:
        self.path = Path(path) if path else DEFAULT_MATRIX

    def load(self) -> list[CapabilityDescriptor]:
        if not self.path.is_file():
            return []
        raw = json.loads(self.path.read_text(encoding="utf-8"))
        items = raw.get("capabilities") if isinstance(raw, dict) else raw
        return [CapabilityDescriptor.from_dict(x) for x in (items or [])]

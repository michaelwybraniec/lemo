"""Framework version + in-scope concept derivation for gap_analysis (009 US4 / 9.8)."""

from __future__ import annotations

import json
import os
import re
from pathlib import Path
from typing import Any

from lemo.application.health import DEFAULT_FRAMEWORK

_PHASE_RE = re.compile(r"\bphase\s*([0-9]+)\b", re.I)
_DIM_RE = re.compile(r"\b(?:dimension|dim)\s*([0-9]+)\b", re.I)
_PATH_PHASE = re.compile(r"phases/0?([0-9]+)-", re.I)
_PATH_DIM = re.compile(r"dimensions/0?([0-9]+)-", re.I)

# Situation keywords → dimension ids (009.8)
_DIM_KEYWORDS: list[tuple[re.Pattern[str], int]] = [
    (re.compile(r"engineering\s+excellence", re.I), 8),
    (re.compile(r"business\s+alignment", re.I), 9),
    (re.compile(r"technical\s+operations|service\s+ownership", re.I), 12),
]


def framework_root() -> Path:
    env = (os.environ.get("LEMO_FRAMEWORK_PATH") or "").strip()
    return Path(env) if env else DEFAULT_FRAMEWORK


def read_framework_version(*, override: str | None = None) -> tuple[str, str | None]:
    """Return (version, note). note set when falling back to unknown."""
    if override and str(override).strip():
        return str(override).strip(), None
    mf = framework_root() / "MANIFEST.json"
    try:
        data = json.loads(mf.read_text(encoding="utf-8"))
        ver = data.get("version")
        if ver:
            return str(ver), None
    except (OSError, json.JSONDecodeError, TypeError):
        pass
    return "unknown", "framework_version_unreadable"


def derive_in_scope_concepts(
    situation: str,
    hits: list[Any],
) -> list[str]:
    concepts: list[str] = []
    seen: set[str] = set()

    def add(label: str) -> None:
        if label not in seen:
            seen.add(label)
            concepts.append(label)

    low = situation or ""
    situation_dims: set[int] = set()

    for m in _PHASE_RE.finditer(low):
        add(f"phase:{int(m.group(1))}")
    for m in _DIM_RE.finditer(low):
        n = int(m.group(1))
        situation_dims.add(n)
        add(f"dimension:{n}")
    for pat, n in _DIM_KEYWORDS:
        if pat.search(low):
            situation_dims.add(n)
            add(f"dimension:{n}")
    if re.search(r"twelve\s+dimensions|12\s+dimensions", low, re.I):
        add("twelve-dimensions")

    # Path-derived dims only when situation already named that dim (avoids Dim 2 noise).
    for h in hits:
        path = getattr(h, "path", None) or (h.get("path") if isinstance(h, dict) else "") or ""
        norm = path.replace("\\", "/")
        for m in _PATH_PHASE.finditer(path):
            add(f"phase:{int(m.group(1))}")
        for m in _PATH_DIM.finditer(path):
            n = int(m.group(1))
            if n in situation_dims:
                add(f"dimension:{n}")
        if "twelve-dimensions" in norm and (
            "twelve" in low.lower() or "dimension" in low.lower()
        ):
            add("twelve-dimensions")
        if "01-understand-current-state" in norm:
            add("phase:1")
    return concepts

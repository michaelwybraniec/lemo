"""Scope proposal heuristics (010 US2) — no invented framework doctrine."""

from __future__ import annotations

import re
from typing import Any

from lemo.application.conversation.unknowns_sanitize import (
    is_debris_unknown,
    summarize_situation_for_unknown,
)

_DIM = re.compile(r"(?i)\b(?:dimension|dim)\s*(\d{1,2})\b")
_PHASE = re.compile(r"(?i)\bphase\s*([1-7])\b")


def _scope_source_text(situation: str) -> str:
    """Prefer cleaned situation lines; drop MCP/prompt debris before Dim/Phase scan."""
    cleaned = summarize_situation_for_unknown(situation or "", limit=2000)
    if cleaned:
        return cleaned
    # Line-filter fallback when summary empty
    lines = [
        ln.strip()
        for ln in (situation or "").splitlines()
        if ln.strip() and not is_debris_unknown(ln)
    ]
    return "\n".join(lines) if lines else (situation or "")


def infer_scope_areas(situation: str) -> list[dict[str, Any]]:
    areas: list[dict[str, Any]] = []
    seen: set[str] = set()
    source = _scope_source_text(situation)
    for m in _DIM.finditer(source):
        n = int(m.group(1))
        if 1 <= n <= 12:
            aid = f"dimension-{n:02d}"
            if aid not in seen:
                seen.add(aid)
                areas.append(
                    {"id": aid, "label": f"Dimension {n}", "kind": "dimension"}
                )
    for m in _PHASE.finditer(source):
        n = int(m.group(1))
        if 1 <= n <= 7:
            aid = f"phase-{n:02d}"
            if aid not in seen:
                seen.add(aid)
                areas.append({"id": aid, "label": f"Phase {n}", "kind": "phase"})
    # Soft-confirm mega-scope: keep at most 3 dims + 2 phases in the proposal
    dims = [a for a in areas if a["kind"] == "dimension"][:3]
    phases = [a for a in areas if a["kind"] == "phase"][:2]
    areas = dims + phases
    if not areas:
        areas.append(
            {
                "id": "phase-01",
                "label": "Phase 1 — Understand current state",
                "kind": "phase",
            }
        )
    return areas


def build_scope_proposal(
    situation: str, *, state: str = "proposed"
) -> dict[str, Any]:
    areas = infer_scope_areas(situation)
    multi = len({a["kind"] for a in areas}) > 1 or len(areas) > 2
    return {
        "areas": areas,
        "rationale": (
            "Inferred from your situation text (dimensions/phases mentioned). "
            "Confirm or adjust before deep generate."
            + (
                " Multiple areas detected — soft-confirm before deep generate."
                if multi
                else ""
            )
        ),
        "multi_domain": multi,
        "confirm_options": ["accept", "narrow", "broaden"],
        "state": state,
    }
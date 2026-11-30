"""Shared journey step catalogue (011) — Phases 1–7 use the same six step ids."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

STEP_IDS = (
    "situation",
    "scope",
    "evidence",
    "orient",
    "generate",
    "review",
)

# Backward-compatible alias used across service / tests
JOURNEY_STEPS = STEP_IDS

CONFIRMED_SCOPE_STATES = frozenset({"accepted", "narrowed", "broadened"})


@dataclass(frozen=True)
class JourneyStepDef:
    id: str
    title: str
    entry_hint: str
    exit_criteria: tuple[str, ...]


_SHARED_STEPS: tuple[JourneyStepDef, ...] = (
    JourneyStepDef(
        id="situation",
        title="Situation",
        entry_hint="Describe the current context in the situation field, then Send.",
        exit_criteria=("situation_nonempty",),
    ),
    JourneyStepDef(
        id="scope",
        title="Scope",
        entry_hint="Review the proposed scope. Accept, Narrow, or Broaden before Advance.",
        exit_criteria=("scope_confirmed",),
    ),
    JourneyStepDef(
        id="evidence",
        title="Evidence",
        entry_hint="Attach repo evidence or notes that ground the next orientation step.",
        exit_criteria=("evidence_optional",),
    ),
    JourneyStepDef(
        id="orient",
        title="Orient",
        entry_hint="Use the orientation map to confirm Dimension × Phase focus (soft-confirm).",
        exit_criteria=("orient_reviewed",),
    ),
    JourneyStepDef(
        id="generate",
        title="Generate",
        entry_hint="Generate a grounded deliverable (or note an honest refuse).",
        exit_criteria=("artefact_linked",),
    ),
    JourneyStepDef(
        id="review",
        title="Review",
        entry_hint="Review the artefact, citations, and open unknowns before closing.",
        exit_criteria=("review_complete",),
    ),
)

_STEPS_BY_ID: dict[str, JourneyStepDef] = {s.id: s for s in _SHARED_STEPS}

# Phase-specific entry hint overrides (copy only; same engine)
_PHASE_ENTRY_HINTS: dict[int, dict[str, str]] = {
    1: {
        "situation": "Capture how work is done today — people, tools, and pain points.",
        "scope": "Confirm which Dimensions/Phases bound the current-state review.",
        "generate": "Generate a gap analysis of current vs framework expectations.",
    },
    2: {
        "situation": "Describe the target operating state you want to reach.",
        "scope": "Confirm scope for the target-state definition.",
        "generate": "Generate a target-state oriented gap or outline artefact.",
    },
    3: {
        "situation": "Frame the solution design problem and constraints.",
        "scope": "Confirm design-scope Dimensions/Phases before generating.",
        "generate": "Generate a design-oriented grounded artefact (or refuse honestly).",
    },
    4: {
        "situation": "Describe what is being built and delivery constraints.",
        "scope": "Confirm build-phase scope; soft-confirm before Advance.",
        "generate": "Generate a build/readiness oriented artefact when enabled.",
    },
    5: {
        "situation": "Describe deployment context, environments, and cutover risks.",
        "scope": "Confirm deploy-phase scope before Advance.",
        "generate": "Generate a deploy-readiness artefact or refuse if ungrounded.",
    },
    6: {
        "situation": "Describe operating rhythms, ownership, and run risks.",
        "scope": "Confirm operate-phase scope before Advance.",
        "generate": "Generate an operate-focused grounded artefact when covered.",
    },
    7: {
        "situation": "Describe improvement drivers and feedback loops.",
        "scope": "Confirm improve-phase scope before Advance.",
        "generate": "Generate an improvement/gap artefact grounded in framework refs.",
    },
}

JOURNEY_CATALOGUE: list[dict[str, Any]] = [
    {"id": "phase-01-understand-current-state", "phase": 1, "title": "Understand current state"},
    {"id": "phase-02-define-target-state", "phase": 2, "title": "Define target state"},
    {"id": "phase-03-design-solution", "phase": 3, "title": "Design solution"},
    {"id": "phase-04-build", "phase": 4, "title": "Build"},
    {"id": "phase-05-deploy", "phase": 5, "title": "Deploy"},
    {"id": "phase-06-operate", "phase": 6, "title": "Operate"},
    {"id": "phase-07-improve", "phase": 7, "title": "Improve"},
]


def phase_from_journey_key(journey_key: str) -> int:
    """Extract phase 1–7 from keys like phase-01-…; default 1."""
    key = (journey_key or "").strip().lower()
    for item in JOURNEY_CATALOGUE:
        if item["id"] == key or key.startswith(f"phase-{item['phase']:02d}"):
            return int(item["phase"])
    return 1


def get_step(step_id: str) -> JourneyStepDef:
    if step_id not in _STEPS_BY_ID:
        raise KeyError(f"unknown_step:{step_id}")
    return _STEPS_BY_ID[step_id]


def entry_hint(step_id: str, phase: int | None = None) -> str:
    step = get_step(step_id)
    if phase is not None and phase in _PHASE_ENTRY_HINTS:
        override = _PHASE_ENTRY_HINTS[phase].get(step_id)
        if override:
            return override
    return step.entry_hint


def step_payload(step_id: str, phase: int | None = None) -> dict[str, Any]:
    step = get_step(step_id)
    return {
        "step": step.id,
        "step_title": step.title,
        "entry_hint": entry_hint(step_id, phase),
        "exit_criteria": list(step.exit_criteria),
    }


def steps_preview(phase: int | None = None) -> list[dict[str, str]]:
    return [
        {
            "id": s.id,
            "title": s.title,
            "entry_hint": entry_hint(s.id, phase),
        }
        for s in _SHARED_STEPS
    ]


def enrich_catalogue() -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    for item in JOURNEY_CATALOGUE:
        phase = int(item["phase"])
        out.append(
            {
                **item,
                "steps_preview": [
                    {"id": s["id"], "title": s["title"]} for s in steps_preview(phase)
                ],
            }
        )
    return out

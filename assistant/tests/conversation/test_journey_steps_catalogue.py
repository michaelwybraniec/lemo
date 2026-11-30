"""011 foundation — Phases 1–7 share the six journey step ids."""

from __future__ import annotations

from lemo.application.conversation.journey_steps import (
    JOURNEY_CATALOGUE,
    JOURNEY_STEPS,
    STEP_IDS,
    enrich_catalogue,
    entry_hint,
    get_step,
    phase_from_journey_key,
)


def test_six_shared_step_ids() -> None:
    assert STEP_IDS == JOURNEY_STEPS
    assert list(STEP_IDS) == [
        "situation",
        "scope",
        "evidence",
        "orient",
        "generate",
        "review",
    ]
    assert get_step("scope").exit_criteria == ("scope_confirmed",)


def test_phases_1_to_7_catalogue() -> None:
    phases = {item["phase"] for item in JOURNEY_CATALOGUE}
    assert phases == {1, 2, 3, 4, 5, 6, 7}
    enriched = enrich_catalogue()
    assert len(enriched) == 7
    for item in enriched:
        preview_ids = [s["id"] for s in item["steps_preview"]]
        assert preview_ids == list(STEP_IDS)


def test_phase_entry_hints_differ_for_copy() -> None:
    h1 = entry_hint("situation", 1)
    h4 = entry_hint("situation", 4)
    assert h1 != h4
    assert phase_from_journey_key("phase-04-build") == 4

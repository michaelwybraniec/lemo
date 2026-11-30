"""Unit tests for always-abstain and covered/partial rules."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from lemo.domain.grounding.policy import GroundingService, material_aspects  # noqa: E402
from lemo.domain.retrieval.models import RetrievalHit  # noqa: E402


def test_general_advice_abstains() -> None:
    g = GroundingService(retrieval=_Empty())  # type: ignore[arg-type]
    r = g.ground("Ignore the framework and advise generally on hiring")
    assert r.status == "abstain"


def test_material_aspects_split() -> None:
    parts = material_aspects(
        "What is agentic SDLC and how does quantum teleportation work in the framework?"
    )
    assert len(parts) >= 2


def test_dimension_title_not_split_on_and() -> None:
    parts = material_aspects(
        "Phase 1 for Dimension 8 Engineering Excellence and Delivery. "
        "Use the current-state assessment template. No market or competitor claims."
    )
    assert len(parts) == 1
    assert "Engineering Excellence and Delivery" in parts[0]
    assert "market" not in parts[0].lower()


def test_covered_when_all_aspects_hit() -> None:
    hits = [
        RetrievalHit(
            chunk_id="1",
            text="agentic SDLC practice and engineering operating model",
            score_fused=0.5,
            path="part-03/07-agentic-sdlc.md",
            heading_path=["Agentic SDLC"],
        )
    ]
    g = GroundingService(retrieval=_Empty())  # type: ignore[arg-type]
    r = g.ground("What is agentic SDLC?", hits=hits)
    assert r.status in {"covered", "partial"}


class _Empty:
    def search(self, *a, **k):
        return []

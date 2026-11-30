"""US3 — GroundingResult → GroundedAnswerView."""

from __future__ import annotations

from lemo.application.conversation.service import format_grounded_prose, grounded_view
from lemo.domain.grounding.models import Claim, GroundingResult
from lemo.domain.retrieval.models import RetrievalHit


def _hit(text: str = "Passage about Dimension 1.") -> RetrievalHit:
    return RetrievalHit(
        chunk_id="c1",
        text=text,
        score_fused=0.9,
        path="framework/dimensions/01.md",
        heading_path=["Dimension 1"],
        official_or_local="official",
    )


def test_covered_view_has_citations_and_prose():
    r = GroundingResult(
        status="covered",
        claims=[Claim(text="Dim 1 is product strategy.", kind="synthesis", source_chunk_ids=["c1"])],
        sources=[_hit()],
    )
    view = grounded_view(r, presentation_level="practice")
    assert view["status"] == "covered"
    assert view["citations"][0]["path"].endswith("01.md")
    assert "Dim 1" in view["prose"]
    assert not view["prose"].strip().startswith("{")


def test_partial_exposes_gaps():
    r = GroundingResult(
        status="partial",
        claims=[Claim(text="Some coverage.", kind="synthesis")],
        sources=[_hit()],
        gaps=["Phase 7 not evidenced"],
    )
    view = grounded_view(r, presentation_level=None)
    assert view["status"] == "partial"
    assert "Phase 7" in view["gaps"][0]
    assert "Open gaps" in format_grounded_prose(r) or "Phase 7" in format_grounded_prose(r)


def test_abstain_no_framework_advice():
    r = GroundingResult(status="abstain", abstain_reason="No matching passages.")
    view = grounded_view(r, presentation_level="executive")
    assert view["status"] == "abstain"
    assert view["citations"] == []
    prose = view["prose"].lower()
    assert "can't" in prose or "not enough" in prose or "confident" in prose

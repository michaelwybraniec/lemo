"""US1 — grounded prose formatting."""

from lemo.application.conversation.service import format_grounded_prose
from lemo.domain.grounding.models import Claim, GroundingResult


def test_abstain_is_readable():
    r = GroundingResult(status="abstain", abstain_reason="No matching passages.")
    text = format_grounded_prose(r)
    assert "confident" in text.lower() or "can't" in text.lower()
    assert "No matching passages" in text
    assert not text.strip().startswith("{")


def test_covered_uses_claims():
    r = GroundingResult(
        status="covered",
        claims=[Claim(text="Dimension 1 covers product strategy.", kind="synthesis")],
    )
    text = format_grounded_prose(r)
    assert "Dimension 1" in text
    assert "Covered" in text

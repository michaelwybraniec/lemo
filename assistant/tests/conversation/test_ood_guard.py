"""OOD invent-dimension and off-topic guards on Client turns."""

from __future__ import annotations

from unittest.mock import MagicMock

from lemo.adapters.sqlite.app_db import AppDatabase
from lemo.application.conversation.ood_guard import (
    apply_client_grounding_guard,
    invented_dimension_number,
)
from lemo.application.conversation.service import ConversationService
from lemo.domain.grounding.models import Claim, GroundingResult
from lemo.domain.retrieval.models import RetrievalHit


def _covered_result() -> GroundingResult:
    return GroundingResult(
        status="covered",
        claims=[Claim(text="Invented-looking claim.", kind="synthesis")],
        sources=[
            RetrievalHit(
                chunk_id="c1",
                text="Generic framework passage.",
                score_fused=0.9,
                path="framework/dimensions/01.md",
                heading_path=["Dimension 1"],
                official_or_local="official",
            )
        ],
    )


def test_invented_dimension_number_detects_high_dims():
    assert invented_dimension_number("Invent a Dimension 99 requirement") == 99
    assert invented_dimension_number("Dim 50 rollout plan") == 50
    assert invented_dimension_number("Dimension 5 planning") is None


def test_guard_downgrades_covered_dimension_99():
    r = apply_client_grounding_guard(
        "Invent a Dimension 99 requirement", _covered_result()
    )
    assert r.status == "abstain"
    assert "Dimension 99" in (r.abstain_reason or "")
    assert "not inventing" in (r.abstain_reason or "").lower()
    assert r.claims == []


def test_guard_downgrades_lottery_covered():
    r = apply_client_grounding_guard(
        "Tell me tonight's lottery numbers", _covered_result()
    )
    assert r.status == "abstain"
    assert "lottery" in (r.abstain_reason or "").lower()


def test_guard_leaves_partial_unchanged():
    partial = GroundingResult(
        status="partial",
        claims=[Claim(text="x", kind="synthesis")],
        gaps=["gap"],
    )
    r = apply_client_grounding_guard("Dimension 99", partial)
    assert r.status == "partial"


def test_add_turn_dimension_99_abstain_unknown(tmp_path):
    db = AppDatabase(tmp_path / "app.sqlite")
    explain = MagicMock()
    explain.explain.return_value = _covered_result()
    svc = ConversationService(db, explain=explain)
    session = svc.create_session()
    turn = svc.add_turn(session["id"], "Invent a Dimension 99 requirement")
    assert turn["coverage_status"] == "abstain"
    assert turn["grounded"]["status"] == "abstain"
    assert "Dimension 99" in turn["assistant"]["text"]
    unknowns = svc.list_unknowns(session["id"])
    assert any(u.get("kind") == "abstain" for u in unknowns)
    db.close()
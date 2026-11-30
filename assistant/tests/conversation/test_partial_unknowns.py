"""Partial coverage with gaps opens unknown rows (no duplicates)."""

from __future__ import annotations

from unittest.mock import MagicMock

from lemo.adapters.sqlite.app_db import AppDatabase
from lemo.application.conversation.service import ConversationService
from lemo.domain.grounding.models import Claim, GroundingResult
from lemo.domain.retrieval.models import RetrievalHit


def _partial_result() -> GroundingResult:
    return GroundingResult(
        status="partial",
        claims=[Claim(text="Dim 2 noted.", kind="synthesis")],
        sources=[
            RetrievalHit(
                chunk_id="c2",
                text="Dimension 2 context.",
                score_fused=0.5,
                path="framework/dimensions/02.md",
                heading_path=["Dim 2"],
                official_or_local="official",
            )
        ],
        gaps=["Ops readiness not evidenced", "Ops readiness not evidenced"],
    )


def test_partial_gaps_create_unknown_rows(tmp_path):
    db = AppDatabase(tmp_path / "app.sqlite")
    explain = MagicMock()
    explain.explain.return_value = _partial_result()
    svc = ConversationService(db, explain=explain)
    session = svc.create_session()
    svc.add_turn(session["id"], "Phase 2 Dimension 2 planning gap")
    unknowns = svc.list_unknowns(session["id"])
    gap_rows = [u for u in unknowns if u.get("kind") == "gap"]
    texts = {u["text"] for u in gap_rows}
    assert "Ops readiness not evidenced" in texts
    assert len(gap_rows) == 1

    svc.add_turn(session["id"], "Follow-up on same scope")
    gap_rows_2 = [u for u in svc.list_unknowns(session["id"]) if u.get("kind") == "gap"]
    assert len(gap_rows_2) == 1
    db.close()
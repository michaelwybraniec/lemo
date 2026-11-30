"""011 US2 — journey advance gated on exit criteria + soft-confirm."""

from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path

import pytest

from lemo.adapters.sqlite.app_db import AppDatabase
from lemo.application.conversation.service import (
    ConversationService,
    JourneyAdvanceBlockedError,
    ScopeUnconfirmedError,
)


@pytest.fixture()
def conv(tmp_path):
    db = AppDatabase(tmp_path / "app.sqlite")
    return ConversationService(app_db=db)


def _set_situation(conv: ConversationService, sid: str, text: str) -> None:
    now = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
    conv.app_db.conn.execute(
        "UPDATE client_sessions SET situation=?, title=?, updated_at=? WHERE id=?",
        (text, text[:72], now, sid),
    )
    conv.app_db.conn.commit()


def _seed_abstain_refuse(conv: ConversationService, sid: str) -> None:
    conv._insert_message(
        session_id=sid,
        role="assistant",
        text="Cannot generate: insufficient grounded coverage.",
        coverage_status="abstain",
        structured={"status": "abstain", "code": "abstain", "refuse": True},
    )
    conv.app_db.conn.commit()


def _to_generate(conv: ConversationService, sid: str) -> None:
    """Walk to generate with labelled skips for evidence/orient."""
    _set_situation(conv, sid, "Dimension 8 Phase 1 understand current state")
    assert conv.advance_journey(sid)["step"] == "scope"
    conv.apply_scope(sid, "propose", "Dimension 8 Phase 1")
    conv.apply_scope(sid, "accept")
    assert conv.advance_journey(sid)["step"] == "evidence"
    assert conv.advance_journey(sid, skip="evidence")["step"] == "orient"
    assert conv.advance_journey(sid, skip="orient")["step"] == "generate"


def test_advance_blocked_when_situation_empty(conv: ConversationService) -> None:
    started = conv.start_journey(journey_key="phase-01-understand-current-state")
    with pytest.raises(JourneyAdvanceBlockedError) as exc:
        conv.advance_journey(started["session_id"])
    assert exc.value.code == "situation_required"


def test_advance_blocked_when_scope_proposed(conv: ConversationService) -> None:
    started = conv.start_journey(journey_key="phase-01-understand-current-state")
    sid = started["session_id"]
    _set_situation(conv, sid, "Dimension 2 Phase 1 current state")
    step = conv.advance_journey(sid)
    assert step["step"] == "scope"
    conv.apply_scope(sid, "propose", "Dimension 2 Phase 1")
    with pytest.raises(ScopeUnconfirmedError) as exc:
        conv.advance_journey(sid)
    assert exc.value.code == "scope_unconfirmed"


def test_labelled_skip_allows_advance_past_scope(conv: ConversationService) -> None:
    started = conv.start_journey(journey_key="phase-01-understand-current-state")
    sid = started["session_id"]
    _set_situation(conv, sid, "Dim 2")
    conv.advance_journey(sid)  # → scope
    nxt = conv.advance_journey(sid, skip="scope")
    assert nxt["step"] == "evidence"


def test_accept_allows_advance_past_scope(conv: ConversationService) -> None:
    started = conv.start_journey(journey_key="phase-02-define-target-state")
    sid = started["session_id"]
    assert started["phase"] == 2
    _set_situation(conv, sid, "Dimension 8 Phase 2 target")
    conv.advance_journey(sid)  # → scope
    conv.apply_scope(sid, "propose", "Dimension 8 Phase 2")
    conv.apply_scope(sid, "accept")
    nxt = conv.advance_journey(sid)
    assert nxt["step"] == "evidence"


def test_evidence_blocked_without_bind_or_skip(conv: ConversationService) -> None:
    started = conv.start_journey(journey_key="phase-01-understand-current-state")
    sid = started["session_id"]
    _set_situation(conv, sid, "Dim 1")
    conv.advance_journey(sid)
    conv.advance_journey(sid, skip="scope")
    with pytest.raises(JourneyAdvanceBlockedError) as exc:
        conv.advance_journey(sid)
    assert exc.value.code == "evidence_required"


def test_orient_blocked_without_map_or_skip(conv: ConversationService) -> None:
    started = conv.start_journey(journey_key="phase-01-understand-current-state")
    sid = started["session_id"]
    _set_situation(conv, sid, "Dim 1")
    conv.advance_journey(sid)
    conv.advance_journey(sid, skip="scope")
    conv.advance_journey(sid, skip="evidence")
    with pytest.raises(JourneyAdvanceBlockedError) as exc:
        conv.advance_journey(sid)
    assert exc.value.code == "orient_required"
    # Map view marks orient_seen
    conv.orientation_map(sid)
    nxt = conv.advance_journey(sid)
    assert nxt["step"] == "generate"


def test_generate_blocked_without_artefact_or_refuse(conv: ConversationService) -> None:
    started = conv.start_journey(journey_key="phase-01-understand-current-state")
    sid = started["session_id"]
    _to_generate(conv, sid)
    with pytest.raises(JourneyAdvanceBlockedError) as exc:
        conv.advance_journey(sid)
    assert exc.value.code == "generate_required"


def test_phase1_refuse_path_to_review_then_complete(conv: ConversationService) -> None:
    """SC-002 refuse fidelity — no invented deliverable; refuse_visible on advance."""
    started = conv.start_journey(journey_key="phase-01-understand-current-state")
    sid = started["session_id"]
    _to_generate(conv, sid)
    _seed_abstain_refuse(conv, sid)
    review = conv.advance_journey(sid)
    assert review["step"] == "review"
    assert review["status"] == "active"
    assert review.get("refuse_visible") is True
    done = conv.advance_journey(sid)
    assert done["status"] == "completed"


def test_phase1_evidence_bind_then_map_then_generate_skip(
    conv: ConversationService, tmp_path: Path
) -> None:
    """Evidence via real bind + orient via map; generate via labelled skip."""
    started = conv.start_journey(journey_key="phase-01-understand-current-state")
    sid = started["session_id"]
    _set_situation(conv, sid, "Dimension 8 Phase 1 with local evidence")
    assert conv.advance_journey(sid)["step"] == "scope"
    conv.apply_scope(sid, "propose", "Dimension 8 Phase 1")
    conv.apply_scope(sid, "accept")
    assert conv.advance_journey(sid)["step"] == "evidence"
    local = tmp_path / "repo"
    local.mkdir()
    bound = conv.bind_repo_path(sid, str(local))
    assert bound.get("outcome") == "accepted"
    assert conv.advance_journey(sid)["step"] == "orient"
    conv.orientation_map(sid)
    assert conv.advance_journey(sid)["step"] == "generate"
    # Generate via refuse (honest) rather than SQL artefact link
    _seed_abstain_refuse(conv, sid)
    review = conv.advance_journey(sid)
    assert review["step"] == "review"
    assert review.get("refuse_visible") is True


def test_mid_exit_preserves_session_scope_messages_and_evidence(
    conv: ConversationService, tmp_path: Path
) -> None:
    started = conv.start_journey(journey_key="phase-01-understand-current-state")
    sid = started["session_id"]
    _set_situation(conv, sid, "Exit mid journey preserves me")
    conv.advance_journey(sid)
    conv.apply_scope(sid, "propose", "Dimension 3 Phase 1")
    conv.apply_scope(sid, "accept")
    local = tmp_path / "checkout"
    local.mkdir()
    conv.bind_repo_path(sid, str(local))
    conv._insert_message(session_id=sid, role="user", text="Exit mid journey preserves me")
    conv._insert_message(
        session_id=sid,
        role="assistant",
        text="Grounded reply",
        coverage_status="partial",
    )
    conv.app_db.conn.commit()
    exited = conv.advance_journey(sid, exit=True)
    assert exited["status"] == "exited"
    sess = conv.get_session(sid)
    assert sess is not None
    assert sess.get("situation")
    assert sess.get("scope_state") == "accepted"
    assert sess.get("repo_path") == str(local)
    mem = conv.memory_snapshot(sid)
    assert mem["scope_state"] == "accepted"
    assert "accepted:" in str(mem.get("evidence_binding") or "")
    assert len(conv.list_messages(sid)) >= 2


def test_journey_propose_caps_mega_scope(conv: ConversationService) -> None:
    """SC-010 — journey/session propose path holds ≤3 dims / ≤2 phases."""
    started = conv.start_journey(journey_key="phase-01-understand-current-state")
    sid = started["session_id"]
    mega = (
        "Dimension 1 Dimension 2 Dimension 3 Dimension 4 Dimension 5 "
        "Phase 1 Phase 2 Phase 3 Phase 4"
    )
    out = conv.apply_scope(sid, "propose", mega)
    areas = (out.get("scope_proposal") or {}).get("areas") or []
    dims = [a for a in areas if a.get("kind") == "dimension"]
    phases = [a for a in areas if a.get("kind") == "phase"]
    assert len(dims) <= 3
    assert len(phases) <= 2
    assert out["scope_state"] == "proposed"

"""011 US4 — unknown resolve note rules."""

from __future__ import annotations

import uuid

import pytest

from lemo.adapters.sqlite.app_db import AppDatabase
from lemo.application.conversation.service import ConversationService


@pytest.fixture()
def conv(tmp_path):
    db = AppDatabase(tmp_path / "app.sqlite")
    return ConversationService(app_db=db)


def _seed_unknown(conv: ConversationService, session_id: str) -> str:
    uid = str(uuid.uuid4())
    from datetime import datetime, timezone

    now = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
    conv.app_db.conn.execute(
        """
        INSERT INTO client_unknowns(
          id, session_id, kind, text, status, user_note, source_turn_id, created_at
        ) VALUES (?,?,?,?,?,?,?,?)
        """,
        (uid, session_id, "gap", "Need product evidence for Dim 2", "open", None, None, now),
    )
    conv.app_db.conn.commit()
    return uid


def test_user_provided_requires_nonempty_note(conv: ConversationService) -> None:
    sess = conv.create_session()
    uid = _seed_unknown(conv, sess["id"])
    with pytest.raises(ValueError, match="user_provided_note_required"):
        conv.resolve_unknown(sess["id"], uid, action="user_provided", note="  ")
    out = conv.resolve_unknown(
        sess["id"], uid, action="user_provided", note="We use Jira for tracking"
    )
    assert out["status"] == "user_provided"


def test_dismiss_requires_nonempty_note(conv: ConversationService) -> None:
    sess = conv.create_session()
    uid = _seed_unknown(conv, sess["id"])
    with pytest.raises(ValueError, match="dismiss_note_required"):
        conv.resolve_unknown(sess["id"], uid, action="dismiss", note="")
    out = conv.resolve_unknown(
        sess["id"], uid, action="dismiss", note="out of scope for this review"
    )
    assert out["status"] == "dismissed"

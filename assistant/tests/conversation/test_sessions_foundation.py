"""010 foundation — ConversationService sessions."""

from __future__ import annotations

from lemo.adapters.sqlite.app_db import AppDatabase
from lemo.application.conversation.service import ConversationService


def test_create_and_list_sessions(tmp_path):
    db = AppDatabase(tmp_path / "app.sqlite")
    svc = ConversationService(db)
    s = svc.create_session(title="Probe")
    assert s["id"]
    assert s["scope_state"] == "none"
    listed = svc.list_sessions()
    assert any(x["id"] == s["id"] for x in listed)
    db.close()

"""US2 scope state machine."""

from __future__ import annotations

import pytest

from lemo.adapters.sqlite.app_db import AppDatabase
from lemo.application.conversation.service import ConversationService


@pytest.fixture()
def conv(tmp_path):
    db = AppDatabase(tmp_path / "app.sqlite")
    return ConversationService(db)


def test_scope_proposed_on_first_turn(conv):
    s = conv.create_session()
    turn = conv.add_turn(s["id"], "We are in Phase 2 for Dimension 5.")
    assert turn["scope_proposal"] is not None
    assert turn["scope_proposal"]["state"] == "proposed"
    sess = conv.get_session(s["id"])
    assert sess["scope_state"] == "proposed"


def test_scope_accept(conv):
    s = conv.create_session()
    conv.add_turn(s["id"], "Phase 1 current state")
    out = conv.apply_scope(s["id"], "accept")
    assert out["scope_state"] == "accepted"


def test_scope_map_propose_soft_confirm(conv):
    s = conv.create_session()
    conv.add_turn(s["id"], "Phase 1 Dim 8 planning")
    out = conv.apply_scope(s["id"], "propose", note="Dimension 12 Phase 5")
    assert out["scope_state"] == "proposed"
    assert out["scope_proposal"]["state"] == "proposed"
    ids = {a["id"] for a in out["scope_proposal"]["areas"]}
    assert "dimension-08" in ids or "dimension-12" in ids
    # Soft-confirm still required — not silently accepted/broadened
    assert out["scope_state"] != "accepted"
    assert out["scope_state"] != "broadened"


def test_scope_broaden_re_caps_mega_scope(conv):
    s = conv.create_session()
    conv.add_turn(
        s["id"],
        "Dim 1 Dim 2 Dim 3 Dim 4 Dim 5 Dim 6 Phase 1 Phase 2 Phase 3",
    )
    out = conv.apply_scope(
        s["id"],
        "broaden",
        note="Dimension 7 Dimension 8 Dimension 9 Phase 4 Phase 5",
    )
    areas = out["scope_proposal"]["areas"]
    dims = [a for a in areas if a["kind"] == "dimension"]
    phases = [a for a in areas if a["kind"] == "phase"]
    assert len(dims) <= 3
    assert len(phases) <= 2
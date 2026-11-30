"""Unknowns panel honesty — no MCP/prompt debris (010 US11 / SC-011)."""

from __future__ import annotations

from unittest.mock import MagicMock

from lemo.adapters.sqlite.app_db import AppDatabase
from lemo.application.conversation.service import ConversationService
from lemo.application.conversation.unknowns_sanitize import (
    abstain_unknown_text,
    is_debris_unknown,
    sanitize_gap_text,
)
from lemo.application.conversation.scope import infer_scope_areas
from lemo.domain.grounding.models import Claim, GroundingResult
from lemo.domain.retrieval.models import RetrievalHit


def test_debris_detection():
    assert is_debris_unknown("Use ONLY Lemo MCP tools. Do not invent framework content.")
    assert is_debris_unknown("skills_discover(situation='ONE-FRONT Dim 8')")
    assert is_debris_unknown("repo_path: /Users/me/one-front")
    assert is_debris_unknown("Soft-confirm before generate_deliverable()")
    assert not is_debris_unknown("Ops readiness not evidenced for Dimension 8")


def test_sanitize_gap_rejects_tool_calls():
    assert sanitize_gap_text("skills_discover(situation='x')") is None
    assert sanitize_gap_text("Missing owner for Dimension 8 RACI") == (
        "Missing owner for Dimension 8 RACI"
    )


def test_abstain_unknown_uses_reason_not_full_prompt():
    situation = (
        "Use ONLY Lemo MCP tools. Do not invent framework content.\n"
        "ONE-FRONT Phase 1 Dim 8 engineering excellence\n"
        "skills_discover(situation='junk')"
    )
    label = abstain_unknown_text(situation, "No matching framework passages")
    assert label is not None
    assert "MCP" not in label
    assert "skills_discover" not in label
    assert "Framework cannot answer" in label
    assert "Dim 8" in label or "ONE-FRONT" in label


def test_add_turn_abstain_does_not_store_prompt_blob(tmp_path):
    db = AppDatabase(tmp_path / "app.sqlite")
    explain = MagicMock()
    explain.explain.return_value = GroundingResult(
        status="abstain",
        abstain_reason="No matching passages.",
        gaps=[],
    )
    svc = ConversationService(db, explain=explain)
    session = svc.create_session()
    blob = (
        "Use ONLY Lemo MCP tools. Do not invent framework content.\n"
        "Phase 1 current state for Dim 8 engineering excellence.\n"
        "repo_path: /Users/michaelwybraniec/Documents/GitHub/one-front\n"
        "skills_discover(situation='ONE-FRONT')"
    )
    svc.add_turn(session["id"], blob)
    unknowns = svc.list_unknowns(session["id"])
    assert unknowns, "expected a framework-cannot-answer unknown"
    for u in unknowns:
        assert "MCP" not in u["text"]
        assert "skills_discover" not in u["text"]
        assert "repo_path" not in u["text"].lower()
        assert u.get("label") == "framework-cannot-answer"
    db.close()


def test_list_unknowns_hides_legacy_debris_rows(tmp_path):
    db = AppDatabase(tmp_path / "app.sqlite")
    svc = ConversationService(db)
    session = svc.create_session()
    sid = session["id"]
    # Inject legacy polluted row
    db.conn.execute(
        """
        INSERT INTO client_unknowns(
          id, session_id, kind, text, status, user_note, source_turn_id, created_at
        ) VALUES (?,?,?,?,?,?,?,?)
        """,
        (
            "u-debris",
            sid,
            "gap",
            "Use ONLY Lemo MCP tools. Do not invent framework content.",
            "open",
            None,
            None,
            "2026-01-01T00:00:00",
        ),
    )
    db.conn.execute(
        """
        INSERT INTO client_unknowns(
          id, session_id, kind, text, status, user_note, source_turn_id, created_at
        ) VALUES (?,?,?,?,?,?,?,?)
        """,
        (
            "u-good",
            sid,
            "gap",
            "Missing test script for Dimension 8",
            "open",
            None,
            None,
            "2026-01-01T00:00:01",
        ),
    )
    db.conn.commit()
    items = svc.list_unknowns(sid)
    texts = {u["text"] for u in items}
    assert "Missing test script for Dimension 8" in texts
    assert not any("MCP" in t for t in texts)
    db.close()


def test_scope_ignores_debris_and_caps_mega_scope():
    situation = (
        "Use ONLY Lemo MCP tools.\n"
        "Phase 1 Dim 8 excellence; Dim 9 alignment; Dim 12 / Phase 5 ops; "
        "also Dimension 1 Dimension 2 Dimension 3 Dimension 4.\n"
        "skills_discover(situation='x')"
    )
    areas = infer_scope_areas(situation)
    dims = [a for a in areas if a["kind"] == "dimension"]
    phases = [a for a in areas if a["kind"] == "phase"]
    assert len(dims) <= 3
    assert len(phases) <= 2
    assert any(a["id"] == "dimension-08" for a in dims) or any(
        "8" in a["label"] for a in dims
    )


def test_partial_gap_debris_skipped(tmp_path):
    db = AppDatabase(tmp_path / "app.sqlite")
    explain = MagicMock()
    explain.explain.return_value = GroundingResult(
        status="partial",
        claims=[Claim(text="Dim 8 noted.", kind="synthesis")],
        sources=[
            RetrievalHit(
                chunk_id="c1",
                text="Dimension 8 context.",
                score_fused=0.5,
                path="framework/dimensions/08.md",
                heading_path=["Dim 8"],
                official_or_local="official",
            )
        ],
        gaps=[
            "skills_discover(situation='junk')",
            "Missing yarn test script evidence",
        ],
    )
    svc = ConversationService(db, explain=explain)
    session = svc.create_session()
    svc.add_turn(session["id"], "Phase 1 Dim 8 close check")
    gaps = [u for u in svc.list_unknowns(session["id"]) if u["kind"] == "gap"]
    assert len(gaps) == 1
    assert "yarn test" in gaps[0]["text"]
    db.close()

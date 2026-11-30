"""011 US2 — HTTP journey contracts."""

from __future__ import annotations

from pathlib import Path


def test_advance_returns_scope_unconfirmed(client) -> None:
    http, _ = client
    start = http.post("/journeys/phase-01/start", json={})
    assert start.status_code == 201
    body = start.json()
    sid = body["session_id"]
    assert body.get("step") == "situation"
    assert body.get("step_title")
    assert body.get("entry_hint")

    # situation empty → blocked
    blocked_sit = http.post(f"/sessions/{sid}/journeys/advance", json={})
    assert blocked_sit.status_code == 409
    assert blocked_sit.json().get("code") == "situation_required"

    # seed situation via message/session update path: propose after skip situation
    adv1 = http.post(
        f"/sessions/{sid}/journeys/advance", json={"skip": "situation"}
    )
    assert adv1.status_code == 200
    assert adv1.json()["step"] == "scope"

    http.post(
        f"/sessions/{sid}/scope",
        json={"action": "propose", "note": "Dimension 1 Phase 1"},
    )
    blocked = http.post(f"/sessions/{sid}/journeys/advance", json={})
    assert blocked.status_code == 409
    assert blocked.json().get("code") == "scope_unconfirmed"


def test_start_phases_2_to_7_include_step_title(client) -> None:
    http, _ = client
    for phase in range(2, 8):
        res = http.post(f"/journeys/phase-{phase:02d}/start", json={})
        assert res.status_code == 201, phase
        body = res.json()
        assert body.get("phase") == phase
        assert body.get("step") == "situation"
        assert body.get("step_title")
        assert body.get("entry_hint")


def test_journeys_list_steps_preview(client) -> None:
    http, _ = client
    res = http.get("/journeys")
    assert res.status_code == 200
    journeys = res.json().get("journeys") or []
    assert len(journeys) == 7
    assert journeys[0].get("steps_preview")
    assert journeys[0]["steps_preview"][0]["title"]


def test_mid_exit_preserves_session_http(client, tmp_path: Path) -> None:
    http, _ = client
    start = http.post("/journeys/phase-01/start", json={}).json()
    sid = start["session_id"]
    http.post(f"/sessions/{sid}/messages", json={"text": "Phase 1 mid-exit keep me"})
    http.post(f"/sessions/{sid}/journeys/advance", json={})  # → scope
    http.post(f"/sessions/{sid}/scope", json={"action": "accept"})
    local = tmp_path / "checkout"
    local.mkdir()
    bind = http.post(
        f"/sessions/{sid}/repo_path", json={"repo_path": str(local)}
    )
    assert bind.status_code == 200
    exited = http.post(f"/sessions/{sid}/journeys/advance", json={"exit": True})
    assert exited.status_code == 200
    assert exited.json()["status"] == "exited"
    sess = http.get(f"/sessions/{sid}")
    assert sess.status_code == 200
    body = sess.json()
    session = body.get("session") or body
    assert session.get("scope_state") == "accepted"
    assert session.get("repo_path") == str(local)
    mem = http.get(f"/sessions/{sid}/memory")
    assert mem.status_code == 200
    assert mem.json().get("scope_state") == "accepted"
    assert "accepted:" in str(mem.json().get("evidence_binding") or "")


def test_refuse_path_advance_to_review_http(client) -> None:
    """SC-002 — generate refuse → review with refuse_visible (no invented artefact)."""
    http, lemo = client
    start = http.post("/journeys/phase-01/start", json={}).json()
    sid = start["session_id"]
    http.post(
        f"/sessions/{sid}/messages",
        json={"text": "Dimension 8 Phase 1 understand current state"},
    )
    http.post(f"/sessions/{sid}/journeys/advance", json={})  # → scope
    http.post(f"/sessions/{sid}/scope", json={"action": "accept"})
    assert http.post(f"/sessions/{sid}/journeys/advance", json={}).json()["step"] == "evidence"
    assert (
        http.post(
            f"/sessions/{sid}/journeys/advance", json={"skip": "evidence"}
        ).json()["step"]
        == "orient"
    )
    assert (
        http.post(
            f"/sessions/{sid}/journeys/advance", json={"skip": "orient"}
        ).json()["step"]
        == "generate"
    )
    # Seed honest refuse as latest assistant turn (same app_db as HTTP)
    from datetime import datetime, timedelta, timezone
    import json
    import uuid

    later = (
        datetime.now(timezone.utc).replace(microsecond=0) + timedelta(seconds=2)
    ).isoformat()
    lemo.app_db.conn.execute(
        """
        INSERT INTO client_messages(
          id, session_id, role, created_at, text, structured_json, coverage_status
        ) VALUES (?,?,?,?,?,?,?)
        """,
        (
            str(uuid.uuid4()),
            sid,
            "assistant",
            later,
            "Refuse: cannot generate gap analysis without coverage.",
            json.dumps({"status": "abstain", "code": "abstain", "refuse": True}),
            "abstain",
        ),
    )
    lemo.app_db.conn.commit()
    review = http.post(f"/sessions/{sid}/journeys/advance", json={})
    assert review.status_code == 200, review.json()
    body = review.json()
    assert body["step"] == "review"
    assert body["status"] == "active"
    assert body.get("refuse_visible") is True

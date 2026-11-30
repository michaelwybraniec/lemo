"""011 US4 — HTTP unknowns resolve/dismiss."""

from __future__ import annotations


def test_resolve_and_dismiss_contract(client) -> None:
    http, lemo = client
    sid = http.post("/sessions", json={}).json()["id"]
    from datetime import datetime, timezone
    import uuid

    now = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
    uid = str(uuid.uuid4())
    lemo.app_db.conn.execute(
        """
        INSERT INTO client_unknowns(
          id, session_id, kind, text, status, user_note, source_turn_id, created_at
        ) VALUES (?,?,?,?,?,?,?,?)
        """,
        (uid, sid, "gap", "Need evidence for coverage claim", "open", None, None, now),
    )
    lemo.app_db.conn.commit()

    bad = http.post(
        f"/sessions/{sid}/unknowns/{uid}",
        json={"action": "user_provided", "note": ""},
    )
    assert bad.status_code == 400

    ok_res = http.post(
        f"/sessions/{sid}/unknowns/{uid}",
        json={"action": "user_provided", "note": "Provided in workshop notes"},
    )
    assert ok_res.status_code == 200
    assert ok_res.json()["status"] == "user_provided"

    uid2 = str(uuid.uuid4())
    lemo.app_db.conn.execute(
        """
        INSERT INTO client_unknowns(
          id, session_id, kind, text, status, user_note, source_turn_id, created_at
        ) VALUES (?,?,?,?,?,?,?,?)
        """,
        (uid2, sid, "gap", "Secondary open item", "open", None, None, now),
    )
    lemo.app_db.conn.commit()
    dismiss_empty = http.post(
        f"/sessions/{sid}/unknowns/{uid2}",
        json={"action": "dismiss", "note": ""},
    )
    assert dismiss_empty.status_code == 400

    dismiss = http.post(
        f"/sessions/{sid}/unknowns/{uid2}",
        json={"action": "dismiss", "note": "out of scope"},
    )
    assert dismiss.status_code == 200
    assert dismiss.json()["status"] == "dismissed"

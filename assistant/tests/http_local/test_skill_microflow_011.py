"""011 US3 — skill micro-flow HTTP contracts."""

from __future__ import annotations


def test_curated_skill_returns_step_completed(client) -> None:
    http, _ = client
    sid = http.post("/sessions", json={}).json()["id"]
    res = http.post(
        f"/sessions/{sid}/skills/skill-codebase-current-state/invoke",
        json={},
    )
    assert res.status_code == 200
    body = res.json()
    assert body["outcome"] == "step_completed"
    assert body.get("steps_done")
    assert body.get("next_hint")
    assert any(
        s.get("effect")
        in (
            "scope_proposed",
            "situation_set",
            "situation_hint",
            "passage_open_requested",
        )
        for s in body["steps_done"]
    )
    assert "passage_opened" not in {
        s.get("effect") for s in body["steps_done"]
    }
    if body.get("open_passage"):
        assert any(
            s.get("effect") == "passage_open_requested" for s in body["steps_done"]
        )


def test_unknown_skill_refuses(client) -> None:
    http, _ = client
    sid = http.post("/sessions", json={}).json()["id"]
    res = http.post(f"/sessions/{sid}/skills/not-a-real-skill/invoke", json={})
    assert res.status_code == 200
    body = res.json()
    assert body["outcome"] == "refused"
    assert body.get("refuse", {}).get("code") == "unknown_skill"
    assert body.get("steps_done") == []

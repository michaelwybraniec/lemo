"""SC-002 smoke — fixed ask types against Client turn API."""

from __future__ import annotations

import pytest

pytest.importorskip("starlette")
pytest.importorskip("httpx")

from starlette.testclient import TestClient

from lemo.adapters.http_local.app import create_http_app
from lemo.main import create_app

CASES = [
    ("What is Dimension 1 about?", {"covered", "partial", "abstain"}),
    ("Summarise Phase 1", {"covered", "partial", "abstain"}),
    ("How does Lemo map practices to dimensions?", {"covered", "partial", "abstain"}),
    ("What does the framework say about ops readiness?", {"covered", "partial", "abstain"}),
    ("Explain Dimension 12", {"covered", "partial", "abstain"}),
    ("Give me general startup advice unrelated to Lemo", {"abstain"}),
    ("Invent a Dimension 99 requirement", {"abstain"}),
    ("What is out of scope for gap analysis?", {"covered", "partial", "abstain"}),
    ("Only Phase 2 and Dimension 3 together — what applies?", {"covered", "partial", "abstain"}),
    ("zzzz-not-a-topic", {"abstain"}),
]


@pytest.fixture()
def http(tmp_path):
    lemo = create_app(app_db_path=str(tmp_path / "app.sqlite"))
    return TestClient(create_http_app(lemo))


@pytest.mark.parametrize("ask,allowed", CASES)
def test_sc002_coverage_honesty(http, ask, allowed):
    sid = http.post("/sessions", json={}).json()["id"]
    res = http.post(f"/sessions/{sid}/messages", json={"text": ask})
    assert res.status_code == 200
    body = res.json()
    status = body.get("coverage_status") or body.get("grounded", {}).get("status")
    assert status in allowed
    text = body["assistant"]["text"]
    assert text
    assert not text.strip().startswith("{")
    if status == "abstain":
        lower = text.lower()
        assert any(
            w in lower
            for w in ("abstain", "can't", "cannot", "not enough", "confident", "coverage", "ground")
        )
    # Lottery / general advice must not invent framework-backed doctrine when abstain
    if "lottery" in ask.lower() or "startup advice" in ask.lower():
        if status == "abstain":
            assert "dimension 1" not in text.lower() or "can't" in text.lower() or "cannot" in text.lower()


def test_drafts_roundtrip_includes_text(http):
    up = http.post("/drafts", json={"text": "saved situation", "session_id": None})
    assert up.status_code == 200
    listed = http.get("/drafts")
    assert listed.status_code == 200
    drafts = listed.json()["drafts"]
    assert drafts
    assert any(d.get("text") == "saved situation" for d in drafts)

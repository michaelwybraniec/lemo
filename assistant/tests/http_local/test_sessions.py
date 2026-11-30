"""010 US1 — sessions + message turns."""

from __future__ import annotations

import pytest

pytest.importorskip("starlette")
pytest.importorskip("httpx")

from starlette.testclient import TestClient

from lemo.adapters.http_local.app import create_http_app
from lemo.main import create_app


@pytest.fixture()
def client(tmp_path):
    lemo = create_app(app_db_path=str(tmp_path / "app.sqlite"))
    return TestClient(create_http_app(lemo)), lemo


def test_create_session_and_turn(client):
    http, _ = client
    res = http.post("/sessions", json={})
    assert res.status_code == 201
    sid = res.json()["id"]

    turn = http.post(f"/sessions/{sid}/messages", json={"text": "What is Dimension 1?"})
    assert turn.status_code == 200
    body = turn.json()
    assert body["user"]["role"] == "user"
    assert body["assistant"]["role"] == "assistant"
    assert isinstance(body["assistant"]["text"], str)
    assert body["assistant"]["text"]
    assert "{" not in body["assistant"]["text"][:2]  # not raw JSON dump
    assert body["coverage_status"] in ("covered", "partial", "abstain")


def test_empty_message_rejected(client):
    http, _ = client
    sid = http.post("/sessions", json={}).json()["id"]
    res = http.post(f"/sessions/{sid}/messages", json={"text": "   "})
    assert res.status_code == 400


def test_missing_session_404(client):
    http, _ = client
    res = http.post(
        "/sessions/00000000-0000-0000-0000-000000000000/messages",
        json={"text": "hello"},
    )
    assert res.status_code == 404


def test_get_session_includes_messages(client):
    http, _ = client
    sid = http.post("/sessions", json={}).json()["id"]
    http.post(f"/sessions/{sid}/messages", json={"text": "ops readiness"})
    got = http.get(f"/sessions/{sid}")
    assert got.status_code == 200
    data = got.json()
    assert data["session"]["id"] == sid
    assert len(data["messages"]) >= 2

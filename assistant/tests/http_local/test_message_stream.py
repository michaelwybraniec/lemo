"""Fused POST /messages SSE (stream=1)."""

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


def test_post_message_fused_sse_final(client):
    http, _ = client
    sid = http.post("/sessions", json={"situation": "Dimension 1"}).json()["id"]
    res = http.post(
        f"/sessions/{sid}/messages?stream=1",
        json={"text": "What is Dimension 1 in Phase 1?"},
        headers={"Accept": "text/event-stream"},
    )
    assert res.status_code == 200
    assert res.headers["content-type"].startswith("text/event-stream")
    body = res.text
    assert "event: status" in body
    assert "retrieving" in body
    assert "grounding" in body
    assert "event: final" in body
    assert "assistant" in body
    assert "coverage_status" in body
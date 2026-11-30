"""010 backend HTTP — scope, memory, map, llm, repo, journeys, setup."""

from __future__ import annotations

import pytest

pytest.importorskip("starlette")
pytest.importorskip("httpx")

from starlette.testclient import TestClient

from lemo.adapters.http_local.app import create_http_app
from lemo.main import create_app


@pytest.fixture()
def http_client(tmp_path):
    lemo = create_app(app_db_path=str(tmp_path / "app.sqlite"))
    return TestClient(create_http_app(lemo)), lemo


def test_scope_http(http_client):
    http, _ = http_client
    sid = http.post("/sessions", json={}).json()["id"]
    http.post(f"/sessions/{sid}/messages", json={"text": "Dimension 3 and Phase 2"})
    res = http.post(f"/sessions/{sid}/scope", json={"action": "accept"})
    assert res.status_code == 200
    assert res.json()["scope_state"] == "accepted"


def test_memory_snapshot(http_client):
    http, _ = http_client
    sid = http.post("/sessions", json={}).json()["id"]
    http.post(f"/sessions/{sid}/messages", json={"text": "hello"})
    mem = http.get(f"/sessions/{sid}/memory")
    assert mem.status_code == 200
    body = mem.json()
    assert "scope_state" in body
    assert "presentation_level" in body


def test_orientation_map_no_scores(http_client):
    http, _ = http_client
    sid = http.post("/sessions", json={}).json()["id"]
    http.post(f"/sessions/{sid}/messages", json={"text": "Phase 1 Dimension 4"})
    m = http.get(f"/sessions/{sid}/map")
    assert m.status_code == 200
    data = m.json()
    assert data["invented_scores_forbidden"] is True
    assert "1" in data["dimensions"]
    assert "percent" not in str(data).lower()


def test_generate_refuse_disabled_type(http_client):
    http, _ = http_client
    res = http.post(
        "/deliverables/generate",
        json={"type": "not_a_real_type", "situation": "test"},
    )
    assert res.status_code == 200
    assert res.json().get("code") == "unsupported_type"


def test_palette_registry(http_client):
    http, _ = http_client
    res = http.get("/palette")
    assert res.status_code == 200
    actions = res.json()["actions"]
    assert any(a["id"] == "generate_gap" for a in actions)


def test_cursor_snippet_and_handoff(http_client):
    http, _ = http_client
    snip = http.get("/settings/llm/cursor/snippet")
    assert snip.status_code == 200
    assert "mcp" in snip.json().get("snippet", snip.json()).__str__().lower() or "lemo" in str(
        snip.json()
    ).lower()
    sid = http.post("/sessions", json={}).json()["id"]
    handoff = http.post(f"/sessions/{sid}/cursor-handoff", json={})
    assert handoff.status_code == 200
    assert handoff.json().get("handoff") == "continue_in_cursor"


def test_llm_profiles_no_secret_leak(http_client):
    http, _ = http_client
    created = http.post(
        "/settings/llm/profiles",
        json={
            "name": "test",
            "provider": "openai_compatible",
            "api_key": "sk-secret-value",
        },
    )
    assert created.status_code == 201
    listing = http.get("/settings/llm/profiles")
    profiles = listing.json()["profiles"]
    assert any(p["key_present"] for p in profiles)
    blob = str(listing.content)
    assert "sk-secret" not in blob


def test_repo_path_refuse_url(http_client):
    http, _ = http_client
    sid = http.post("/sessions", json={}).json()["id"]
    res = http.post(
        f"/sessions/{sid}/repo_path",
        json={"repo_path": "https://github.com/org/repo"},
    )
    assert res.status_code == 200
    assert res.json()["outcome"] == "refused"


def test_journeys_list(http_client):
    http, _ = http_client
    res = http.get("/journeys")
    assert res.status_code == 200
    journeys = res.json()["journeys"]
    assert len(journeys) == 7


def test_setup_checklist(http_client):
    http, _ = http_client
    res = http.get("/setup")
    assert res.status_code == 200
    assert "checks" in res.json()
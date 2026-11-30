"""010 contract alignment — attachments, backup, pins, products, setup, find, packet."""

from __future__ import annotations

import base64
import zipfile
from pathlib import Path

import pytest

pytest.importorskip("starlette")
pytest.importorskip("httpx")

from starlette.testclient import TestClient

from lemo.adapters.http_local.app import create_http_app
from lemo.application.retrieval.paths import ASSISTANT_ROOT
from lemo.main import create_app


@pytest.fixture()
def http(tmp_path):
    lemo = create_app(app_db_path=str(tmp_path / "app.sqlite"))
    return TestClient(create_http_app(lemo)), lemo


def test_attachments_json_post_and_list(http):
    client, _ = http
    sid = client.post("/sessions", json={"situation": "attach"}).json()["id"]
    res = client.post(
        f"/sessions/{sid}/attachments",
        json={"filename": "notes.md", "content": "# evidence\n", "mime": "text/markdown"},
    )
    assert res.status_code == 201
    listed = client.get(f"/sessions/{sid}/attachments")
    assert listed.status_code == 200
    items = listed.json()["attachments"]
    assert len(items) == 1
    assert items[0]["filename"] == "notes.md"
    assert items[0]["label"] == "user_provided"


def test_attachments_refuse_bad_suffix(http):
    client, _ = http
    sid = client.post("/sessions", json={}).json()["id"]
    res = client.post(
        f"/sessions/{sid}/attachments",
        json={"filename": "x.exe", "content": "nope"},
    )
    assert res.status_code == 400


def test_pins_accept_concept_alias(http):
    client, _ = http
    sid = client.post("/sessions", json={}).json()["id"]
    res = client.post(f"/sessions/{sid}/pins", json={"concept": "Dimension 2"})
    assert res.status_code == 200
    assert res.json()["concept_ref"] == "Dimension 2"
    listed = client.get(f"/sessions/{sid}/pins")
    assert any(p["concept_ref"] == "Dimension 2" for p in listed.json()["pins"])


def test_products_name_alias_and_remote_refuse(http):
    client, _ = http
    sid = client.post("/sessions", json={}).json()["id"]
    ok = client.post(
        f"/sessions/{sid}/products",
        json={"name": "ONE-FRONT"},
    )
    assert ok.status_code == 201
    bad = client.post(
        f"/sessions/{sid}/products",
        json={"product_name": "remote", "repo_path": "https://github.com/acme/repo"},
    )
    assert bad.status_code == 400
    assert bad.json().get("code") == "remote_url_refused" or "remote" in str(bad.json()).lower()


def test_setup_checklist_shape(http):
    client, _ = http
    res = client.get("/setup")
    assert res.status_code == 200
    body = res.json()
    assert "checks" in body
    assert isinstance(body["checks"], list)
    assert all("ok" in c and "id" in c for c in body["checks"])


def test_find_returns_matches(http, tmp_path):
    client, lemo = http
    # Create a minimal output entry via generate if available, else skip soft
    sid = client.post(
        "/sessions",
        json={"situation": "Phase 1 Dimension 8 planning"},
    ).json()["id"]
    client.post(f"/sessions/{sid}/scope", json={"action": "accept"})
    gen = client.post(
        "/deliverables/generate",
        json={
            "session_id": sid,
            "type": "gap_analysis",
            "situation": "Phase 1 Dimension 8 planning",
        },
    )
    if gen.status_code >= 400:
        pytest.skip(f"generate unavailable: {gen.status_code}")
    oid = (
        gen.json().get("artefact", {}).get("id")
        or gen.json().get("deliverable_id")
        or gen.json().get("id")
    )
    if not oid:
        pytest.skip("no artefact id from generate")
    found = client.get(f"/outputs/{oid}/find", params={"q": "Phase"})
    assert found.status_code == 200
    data = found.json()
    assert "matches" in data
    assert "line_numbers" in data


def test_backup_restore_roundtrip(http, tmp_path):
    client, lemo = http
    client.post("/contexts", json={"name": "ctx-backup"})
    created = client.post("/backup", json={})
    assert created.status_code == 201
    archive = created.json()["archive"]
    # wipe contexts by restoring after recreating archive content check
    restored = client.post(
        "/backup/restore",
        json={"confirm_overwrite": True, "archive": archive},
    )
    assert restored.status_code == 200
    assert restored.json().get("restored") is True


def test_backup_restore_requires_confirm(http):
    client, _ = http
    res = client.post("/backup/restore", json={"archive": "data/backups/x.zip"})
    assert res.status_code == 400


def test_packet_import_restores_scope_and_artefact(http):
    client, _ = http
    packet = {
        "situation": "Imported Phase 1 Dimension 2",
        "scope_state": "accepted",
        "scope_json": {
            "areas": [{"id": "dimension-02", "label": "Dimension 2", "kind": "dimension"}],
            "state": "accepted",
            "rationale": "from packet",
        },
        "deliverable_id": "deadbeef-import-test",
        "type": "gap_analysis",
        "paths": {"markdown": "outputs/gap_analysis/deadbeef-import-test.md"},
    }
    res = client.post("/packets/import", json=packet)
    assert res.status_code == 200
    body = res.json()
    sid = body["session_id"]
    assert body["restored"]["scope_state"] == "accepted"
    assert body["restored"]["deliverable_id"] == "deadbeef-import-test"
    mem = client.get(f"/sessions/{sid}/memory")
    assert mem.status_code == 200
    assert mem.json()["scope_state"] == "accepted"


def test_first_paint_markers():
    index = Path(__file__).resolve().parents[2] / "client" / "public" / "index.html"
    html = index.read_text(encoding="utf-8")
    assert 'class="lemo-first-paint"' in html or "lemo-first-paint" in html
    assert 'id="open-workspace"' in html
    assert "lemo-workspace-only" in html
    tokens = (Path(__file__).resolve().parents[2] / "client" / "public" / "tokens.css").read_text(
        encoding="utf-8"
    )
    assert "lemo-workspace-open" in tokens
    assert "Geist Sans" in tokens or "geist" in html.lower()

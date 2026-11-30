"""010 foundation — localhost health."""

from __future__ import annotations

import pytest

pytest.importorskip("starlette")
pytest.importorskip("httpx")

from starlette.testclient import TestClient

from lemo.adapters.http_local.app import create_http_app
from lemo.main import create_app


def test_health_ok_on_http_local(tmp_path):
    lemo = create_app(app_db_path=str(tmp_path / "app.sqlite"))
    client = TestClient(create_http_app(lemo))
    res = client.get("/health")
    assert res.status_code == 200
    body = res.json()
    assert body.get("http_adapter") == "http_local"
    assert body.get("bind") == "127.0.0.1"
    assert "status" in body


def test_disclosure_endpoint(tmp_path):
    lemo = create_app(app_db_path=str(tmp_path / "app.sqlite"))
    client = TestClient(create_http_app(lemo))
    res = client.get("/disclosure")
    assert res.status_code == 200
    assert "cloud_disclosure" in res.json()


def test_server_refuses_non_loopback():
    from lemo.adapters.http_local.server import main

    with pytest.raises(SystemExit) as ei:
        main(["--host", "0.0.0.0", "--port", "8799"])
    assert ei.value.code == 2

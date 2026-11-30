"""Shared http_local fixtures."""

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

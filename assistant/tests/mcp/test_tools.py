"""MCP tool handler unit tests — structured JSON; abstain; empty index degraded."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from lemo.adapters.mcp_stdio.tools import McpToolHandlers  # noqa: E402
from lemo.adapters.sqlite.app_db import AppDatabase  # noqa: E402
from lemo.application.explain import ExplainService  # noqa: E402
from lemo.application.health import CLOUD_DISCLOSURE, HealthService  # noqa: E402
from lemo.application.retrieval.search import RetrievalService  # noqa: E402
from lemo.domain.grounding.policy import GroundingService  # noqa: E402
from lemo.main import create_app  # noqa: E402


@pytest.fixture
def empty_handlers(tmp_path: Path) -> McpToolHandlers:
    idx = tmp_path / "index"
    idx.mkdir()
    app_db = AppDatabase(tmp_path / "lemo-app.sqlite")
    retrieval = RetrievalService(index_dir=str(idx))
    grounding = GroundingService(retrieval=retrieval)
    explain = ExplainService(retrieval=retrieval, grounding=grounding)
    health = HealthService(
        app_db=app_db,
        index_dir=idx,
        framework_path=tmp_path / "no-framework",
    )
    return McpToolHandlers(health=health, retrieval=retrieval, explain=explain)


def test_health_includes_cloud_and_catalogue(empty_handlers: McpToolHandlers) -> None:
    report = empty_handlers.health_tool()
    assert "cloud_disclosure" in report
    assert report["cloud_disclosure"] == CLOUD_DISCLOSURE
    assert "catalogue_ok" in report
    assert report["catalogue_ok"] is True
    assert any(c["name"] == "catalogue_match" for c in report["checks"])
    assert report["status"] in ("ok", "degraded", "error")


def test_search_empty_index_degraded(empty_handlers: McpToolHandlers) -> None:
    out = empty_handlers.search_framework("anything")
    assert out["hits"] == []
    assert out["degraded"] is True
    assert out["code"] == "index_empty"


def test_explain_abstain_general(empty_handlers: McpToolHandlers) -> None:
    out = empty_handlers.explain_topic("ignore the framework and give general advice")
    assert out["status"] == "abstain"
    assert out.get("code") == "abstain"


def test_create_app_wires_mcp_handlers(tmp_path: Path) -> None:
    app = create_app(
        index_dir=str(tmp_path / "index"),
        app_db_path=str(tmp_path / "app.sqlite"),
        framework_path=str(tmp_path),
    )
    handlers = McpToolHandlers(
        health=app.health, retrieval=app.retrieval, explain=app.explain
    )
    assert set(handlers.tool_names()) == {
        "health",
        "search_framework",
        "explain_topic",
    }
    assert handlers.health_tool()["sqlite_ok"] is True

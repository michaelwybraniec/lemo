"""Catalogue == live registry; drift fails CI and health catalogue_match."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from lemo.adapters.mcp_stdio.catalogue import (  # noqa: E402
    TOOL_REGISTRY,
    catalogue_markdown,
    catalogue_match,
    registry_names,
)
from lemo.adapters.mcp_stdio.prompts import (  # noqa: E402
    discover_skills_for_situation_prompt,
    situation_to_scope_prompt,
)
from lemo.adapters.mcp_stdio.server import create_server  # noqa: E402
from lemo.adapters.sqlite.app_db import AppDatabase  # noqa: E402
from lemo.application.health import IMPLEMENTED_TOOLS, HealthService  # noqa: E402
from lemo.main import create_app  # noqa: E402


def test_registry_equals_implemented_constant() -> None:
    assert registry_names() == frozenset(IMPLEMENTED_TOOLS)


def test_catalogue_markdown_lists_only_registry_tools() -> None:
    md = catalogue_markdown()
    for t in TOOL_REGISTRY:
        assert f"`{t.name}`" in md
    assert "aspirational" not in md.lower() or "no aspirational" in md.lower()
    assert "Anthropic" in md


def test_catalogue_match_ok_when_equal() -> None:
    ok, _ = catalogue_match(registry_names())
    assert ok is True


def test_catalogue_match_fails_on_drift() -> None:
    ok, detail = catalogue_match(frozenset({"health", "search_framework"}))  # missing explain
    assert ok is False
    assert "explain_topic" in detail


def test_health_catalogue_match_errors_on_drift(tmp_path: Path) -> None:
    app_db = AppDatabase(tmp_path / "app.sqlite")
    health = HealthService(
        app_db=app_db,
        index_dir=tmp_path / "index",
        framework_path=tmp_path,
        catalogue_names=frozenset({"health"}),  # intentional drift
    )
    try:
        report = health.report()
        assert report.catalogue_ok is False
        match = next(c for c in report.checks if c.name == "catalogue_match")
        assert match.status == "error"
        assert report.status == "error"
        assert report.code == "catalogue_mismatch"
    finally:
        app_db.close()


def test_server_registers_registry_tools_and_catalogue_resource(tmp_path: Path) -> None:
    import asyncio

    app = create_app(
        index_dir=str(tmp_path / "index"),
        app_db_path=str(tmp_path / "app.sqlite"),
        framework_path=str(tmp_path),
    )
    from lemo.adapters.mcp_stdio.tools import McpToolHandlers

    handlers = McpToolHandlers(
        health=app.health, retrieval=app.retrieval, explain=app.explain
    )
    try:
        server = create_server(handlers)
        tools = asyncio.run(server.list_tools())
        names = {t.name for t in tools}
        assert names == registry_names()

        resources = asyncio.run(server.list_resources())
        uris = {str(r.uri) for r in resources}
        assert "lemo://docs/capability-catalogue" in uris
        assert "lemo://health" in uris
    finally:
        app.retrieval.close()
        app.app_db.close()


def test_situation_to_scope_forbids_invention() -> None:
    text = situation_to_scope_prompt("We need a release train")
    assert "Never invent" in text or "never invent" in text.lower()
    assert "We need a release train" in text


def test_discover_skills_prompt_forbids_invention() -> None:
    text = discover_skills_for_situation_prompt("adopting agentic SDLC")
    assert "never invent" in text.lower() or "Never invent" in text
    assert "skills_discover" in text
    assert "adopting agentic SDLC" in text

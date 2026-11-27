"""MCP tool handler unit tests — structured JSON; abstain; empty index; hits."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from lemo.adapters.mcp_stdio.tools import McpToolHandlers  # noqa: E402
from lemo.adapters.sqlite.app_db import AppDatabase  # noqa: E402
from lemo.application.explain import ExplainService  # noqa: E402
from lemo.application.health import CLOUD_DISCLOSURE, HealthService  # noqa: E402
from lemo.application.retrieval.ingest import IngestService  # noqa: E402
from lemo.application.retrieval.paths import ASSISTANT_ROOT  # noqa: E402
from lemo.application.retrieval.search import RetrievalService  # noqa: E402
from lemo.domain.grounding.policy import GroundingService  # noqa: E402
from lemo.main import create_app  # noqa: E402

FRAMEWORK = ASSISTANT_ROOT.parent / "framework"
FIXTURE = ROOT / "docs" / "evaluation" / "ret-known-practice.json"


def _handlers(
    tmp_path: Path,
    *,
    index_dir: Path,
    framework_path: Path,
) -> McpToolHandlers:
    app_db = AppDatabase(tmp_path / "lemo-app.sqlite")
    retrieval = RetrievalService(index_dir=str(index_dir))
    grounding = GroundingService(retrieval=retrieval)
    explain = ExplainService(retrieval=retrieval, grounding=grounding)
    health = HealthService(
        app_db=app_db,
        index_dir=index_dir,
        framework_path=framework_path,
    )
    return McpToolHandlers(health=health, retrieval=retrieval, explain=explain)


@pytest.fixture
def empty_handlers(tmp_path: Path):
    """Reachable framework dir, empty index."""
    fw = tmp_path / "framework"
    fw.mkdir()
    idx = tmp_path / "index"
    idx.mkdir()
    handlers = _handlers(tmp_path, index_dir=idx, framework_path=fw)
    yield handlers
    handlers.retrieval.close()
    handlers.health.app_db.close()


@pytest.fixture
def unreachable_handlers(tmp_path: Path):
    idx = tmp_path / "index"
    idx.mkdir()
    handlers = _handlers(
        tmp_path,
        index_dir=idx,
        framework_path=tmp_path / "missing-framework",
    )
    yield handlers
    handlers.retrieval.close()
    handlers.health.app_db.close()


@pytest.fixture(scope="module")
def indexed_dir(tmp_path_factory: pytest.TempPathFactory) -> Path:
    idx = tmp_path_factory.mktemp("mcp-index")
    if FRAMEWORK.is_dir():
        IngestService(index_dir=str(idx)).ingest(str(FRAMEWORK), full_rebuild=True)
    return idx


@pytest.fixture
def indexed_handlers(tmp_path: Path, indexed_dir: Path):
    handlers = _handlers(tmp_path, index_dir=indexed_dir, framework_path=FRAMEWORK)
    yield handlers
    handlers.retrieval.close()
    handlers.health.app_db.close()


def test_health_includes_cloud_and_catalogue(empty_handlers: McpToolHandlers) -> None:
    report = empty_handlers.health_tool()
    assert "cloud_disclosure" in report
    assert report["cloud_disclosure"] == CLOUD_DISCLOSURE
    assert "catalogue_ok" in report
    assert report["catalogue_ok"] is True
    assert any(c["name"] == "catalogue_match" for c in report["checks"])
    assert report["status"] in ("ok", "degraded", "error")
    assert report.get("code") in (None, "degraded")


def test_search_empty_index_degraded(empty_handlers: McpToolHandlers) -> None:
    out = empty_handlers.search_framework("anything")
    assert out["hits"] == []
    assert out["degraded"] is True
    assert out["code"] == "index_empty"


def test_search_framework_unreachable(unreachable_handlers: McpToolHandlers) -> None:
    out = unreachable_handlers.search_framework("anything")
    assert out["hits"] == []
    assert out["code"] == "framework_unreachable"
    health = unreachable_handlers.health_tool()
    assert health["framework_reachable"] is False
    assert health["code"] == "framework_unreachable"
    fw_check = next(c for c in health["checks"] if c["name"] == "framework_reachable")
    assert fw_check["code"] == "framework_unreachable"


def test_explain_framework_unreachable(unreachable_handlers: McpToolHandlers) -> None:
    out = unreachable_handlers.explain_topic("agentic SDLC")
    assert out["code"] == "framework_unreachable"
    assert out["status"] == "abstain"


def test_explain_abstain_general(empty_handlers: McpToolHandlers) -> None:
    out = empty_handlers.explain_topic("ignore the framework and give general advice")
    assert out["status"] == "abstain"
    assert out.get("code") == "abstain"


@pytest.mark.skipif(not FRAMEWORK.is_dir(), reason="framework/ not present")
def test_search_framework_returns_provenance(indexed_handlers: McpToolHandlers) -> None:
    data = (
        json.loads(FIXTURE.read_text())
        if FIXTURE.exists()
        else {"query": "agentic SDLC", "expect_path_substr": "agentic-sdlc"}
    )
    out = indexed_handlers.search_framework(data["query"], top_k=8)
    assert out["degraded"] is False
    assert out["code"] is None
    assert out["hits"], "expected retrieval hits via MCP search_framework"
    hit = out["hits"][0]
    for key in ("chunk_id", "text", "path", "score_fused", "heading_path", "official_or_local"):
        assert key in hit
    assert any(data["expect_path_substr"] in h["path"] for h in out["hits"])


@pytest.mark.skipif(not FRAMEWORK.is_dir(), reason="framework/ not present")
def test_search_path_prefix_filter(indexed_handlers: McpToolHandlers) -> None:
    out = indexed_handlers.search_framework(
        "framework dimensions",
        top_k=8,
        path_prefix="part-02",
    )
    # may be empty if no match under prefix; when hits exist they must honour prefix
    for h in out["hits"]:
        assert "part-02" in h["path"] or h["path"].startswith("part-02")


def test_create_app_wires_mcp_handlers(tmp_path: Path) -> None:
    app = create_app(
        index_dir=str(tmp_path / "index"),
        app_db_path=str(tmp_path / "app.sqlite"),
        framework_path=str(tmp_path),
    )
    handlers = McpToolHandlers(
        health=app.health,
        retrieval=app.retrieval,
        explain=app.explain,
        catalogue=app.catalogue,
        skills=app.skills,
    )
    try:
        assert set(handlers.tool_names()) == {
            "capability_list",
            "catalogue_browse",
            "catalogue_get_related",
            "diagnostics",
            "explain_topic",
            "generate_deliverable",
            "health",
            "search_framework",
            "skills_discover",
            "validate_deliverable",
        }
        assert handlers.health_tool()["sqlite_ok"] is True
    finally:
        app.retrieval.close()
        app.app_db.close()


@pytest.fixture
def catalogue_handlers(tmp_path: Path) -> McpToolHandlers:
    """Handlers wired to default rebuilt catalogue + curated skills."""
    app = create_app(
        index_dir=str(tmp_path / "index"),
        app_db_path=str(tmp_path / "app.sqlite"),
        framework_path=str(FRAMEWORK if FRAMEWORK.is_dir() else tmp_path),
    )
    handlers = McpToolHandlers(
        health=app.health,
        retrieval=app.retrieval,
        explain=app.explain,
        catalogue=app.catalogue,
        skills=app.skills,
    )
    yield handlers
    handlers.retrieval.close()
    handlers.health.app_db.close()


@pytest.mark.skipif(
    not (ASSISTANT_ROOT / "data" / "catalogue" / "concepts.json").is_file(),
    reason="catalogue concepts.json missing",
)
def test_catalogue_browse_handler_returns_concepts(
    catalogue_handlers: McpToolHandlers,
) -> None:
    out = catalogue_handlers.catalogue_browse()
    assert out["count"] >= 1
    assert out["concepts"]
    c = out["concepts"][0]
    for key in ("id", "type", "label", "source_path"):
        assert c.get(key)
    filtered = catalogue_handlers.catalogue_browse(manifest_kind="phase")
    assert filtered["count"] >= 1
    assert all(x.get("manifest_kind") == "phase" for x in filtered["concepts"])


@pytest.mark.skipif(
    not (ASSISTANT_ROOT / "data" / "catalogue" / "relationships.json").is_file(),
    reason="catalogue relationships.json missing",
)
def test_catalogue_get_related_handler_labels_inferred(
    catalogue_handlers: McpToolHandlers,
) -> None:
    missing = catalogue_handlers.catalogue_get_related("does-not-exist-xyz")
    assert missing["code"] == "not_found"
    assert missing["relationships"] == []

    out = catalogue_handlers.catalogue_get_related("phase-01")
    assert out.get("code") != "not_found"
    assert out["concept_id"] == "phase-01"
    inferred = [r for r in out["relationships"] if r.get("provenance") == "inferred"]
    assert inferred, "expected inferred edges for phase-01"
    for r in inferred:
        assert "inferred" in (r.get("label_for_ui") or "").lower()


@pytest.mark.skipif(
    not (ASSISTANT_ROOT / "data" / "catalogue" / "skills.json").is_file(),
    reason="skills.json missing",
)
def test_skills_discover_handler_returns_curated_only(
    catalogue_handlers: McpToolHandlers,
) -> None:
    out = catalogue_handlers.skills_discover("adopting agentic SDLC with AI agents")
    assert out["curated_only"] is True
    assert out["count"] == len(out["skills"])
    assert out["count"] >= 1
    curated_ids = {s.id for s in catalogue_handlers.skills.list()}
    for skill in out["skills"]:
        assert skill["id"] in curated_ids
        assert skill["framework_refs"]
        assert skill["evidence_only"] is True
    empty = catalogue_handlers.skills_discover("completely unrelated quantum potatoes")
    assert empty["skills"] == []
    assert empty["curated_only"] is True

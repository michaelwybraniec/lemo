"""MCP handler tests for capability_list / generate / validate."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from lemo.adapters.mcp_stdio.tools import McpToolHandlers  # noqa: E402
from lemo.main import create_app  # noqa: E402


def test_capability_list_and_generate_refuse(tmp_path: Path) -> None:
    app = create_app(
        index_dir=str(tmp_path / "index"),
        app_db_path=str(tmp_path / "app.sqlite"),
        framework_path=str(tmp_path),
        outputs_dir=str(tmp_path / "outputs"),
    )
    handlers = McpToolHandlers(
        health=app.health,
        retrieval=app.retrieval,
        explain=app.explain,
        catalogue=app.catalogue,
        skills=app.skills,
        capabilities=app.capabilities,
        deliverables=app.deliverables,
    )
    try:
        listed = handlers.capability_list()
        assert listed["curated_only"] is True
        assert listed["count"] >= 1
        ids = {c["id"] for c in listed["capabilities"]}
        assert "gap_analysis" in ids
        assert "maturity_assessment" not in ids

        refused = handlers.generate_deliverable("assessment", "anything")
        assert refused.get("code") == "unsupported_type"

        ok = handlers.generate_deliverable(
            "gap_analysis",
            "understand current state",
            {"write": True, "framework_version": "test"},
        )
        assert ok.get("deliverable", {}).get("type") == "gap_analysis"
        assert ok.get("validation", {}).get("ok") is True

        bad = handlers.validate_deliverable(json_obj={"type": "gap_analysis"})
        assert bad["ok"] is False

        idx = handlers.outputs_index()
        assert "entries" in idx
        assert idx["count"] == len(idx["entries"])

        missing = handlers.catalogue_get("no-such-concept")
        assert missing.get("code") == "not_found"
        browsed = handlers.catalogue_browse(type="phase", path_prefix="part")
        assert "concepts" in browsed
    finally:
        app.retrieval.close()
        app.app_db.close()

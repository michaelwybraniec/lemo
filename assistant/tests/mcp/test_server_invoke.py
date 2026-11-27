"""Invoke MCP server tools/resources so decorator wrappers are covered."""

from __future__ import annotations

import asyncio
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from lemo.adapters.mcp_stdio.server import create_server  # noqa: E402
from lemo.adapters.mcp_stdio.tools import McpToolHandlers  # noqa: E402
from lemo.main import create_app  # noqa: E402


def _text(result) -> str:
    parts = []
    for c in getattr(result, "content", None) or []:
        parts.append(getattr(c, "text", "") or "")
    return "".join(parts)


def test_server_call_all_tools_and_resources(tmp_path: Path) -> None:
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
    server = create_server(handlers)

    async def _run() -> None:
        health = json.loads(_text(await server.call_tool("health", {})))
        assert "status" in health

        search = json.loads(
            _text(
                await server.call_tool(
                    "search_framework",
                    {
                        "query": "current state",
                        "top_k": 3,
                        "path_prefix": "overview",
                    },
                )
            )
        )
        assert "hits" in search

        explain = json.loads(
            _text(await server.call_tool("explain_topic", {"query": "current state"}))
        )
        assert "status" in explain or "answer" in explain or "code" in explain

        browse = json.loads(
            _text(
                await server.call_tool(
                    "catalogue_browse",
                    {"type": "phase", "manifest_kind": "phase", "path_prefix": "part"},
                )
            )
        )
        assert "concepts" in browse

        related = json.loads(
            _text(
                await server.call_tool(
                    "catalogue_get_related", {"concept_id": "missing-xyz"}
                )
            )
        )
        assert related.get("code") == "not_found" or "relationships" in related

        skills = json.loads(
            _text(
                await server.call_tool(
                    "skills_discover",
                    {"situation": "adopting agentic SDLC", "top_k": 3},
                )
            )
        )
        assert skills.get("curated_only") is True

        caps = json.loads(_text(await server.call_tool("capability_list", {})))
        assert caps.get("curated_only") is True

        gen = json.loads(
            _text(
                await server.call_tool(
                    "generate_deliverable",
                    {
                        "type": "gap_analysis",
                        "situation": "understand current state",
                        "options": {"write": True, "framework_version": "test"},
                    },
                )
            )
        )
        assert gen.get("deliverable", {}).get("type") == "gap_analysis" or gen.get(
            "code"
        )

        refused = json.loads(
            _text(
                await server.call_tool(
                    "generate_deliverable",
                    {"type": "assessment", "situation": "x"},
                )
            )
        )
        assert refused.get("code") == "unsupported_type"

        validated = json.loads(
            _text(
                await server.call_tool(
                    "validate_deliverable",
                    {"json_obj": {"type": "gap_analysis"}},
                )
            )
        )
        assert validated.get("ok") is False

        diag = json.loads(_text(await server.call_tool("diagnostics", {})))
        assert "framework_tag" in diag
        assert diag.get("confidential_mcp_policy") == "redact"

        for uri in (
            "lemo://health",
            "lemo://docs/capability-catalogue",
            "lemo://outputs/index",
            "lemo://catalogue/missing-xyz",
        ):
            contents = await server.read_resource(uri)
            body = "".join(
                (getattr(c, "text", None) or getattr(c, "content", None) or "")
                for c in (contents or [])
            )
            assert body

    try:
        asyncio.run(_run())
    finally:
        app.retrieval.close()
        app.app_db.close()

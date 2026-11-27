"""SC-001 — automated stdio MCP protocol smoke (Inspector-equivalent)."""

from __future__ import annotations

import asyncio
import json
import os
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

pytest.importorskip("mcp")
from mcp import ClientSession, StdioServerParameters  # noqa: E402
from mcp.client.stdio import stdio_client  # noqa: E402


def _parse_tool(result) -> dict:
    for c in result.content or []:
        text = getattr(c, "text", None)
        if text:
            try:
                return json.loads(text)
            except json.JSONDecodeError:
                return {"raw": text[:400]}
    return {}


def test_stdio_client_session_smoke() -> None:
    async def _run() -> None:
        env = {
            **os.environ,
            "PYTHONPATH": str(ROOT / "src"),
        }
        params = StdioServerParameters(
            command=sys.executable,
            args=["-m", "lemo.adapters.mcp_stdio.server"],
            cwd=str(ROOT),
            env=env,
        )
        async with stdio_client(params) as (read, write):
            async with ClientSession(read, write) as session:
                init = await session.initialize()
                tools = {t.name for t in (await session.list_tools()).tools}
                assert tools == {
                    "health",
                    "search_framework",
                    "explain_topic",
                    "catalogue_browse",
                    "catalogue_get_related",
                    "skills_discover",
                    "capability_list",
                    "generate_deliverable",
                    "validate_deliverable",
                    "diagnostics",
                }

                health = _parse_tool(await session.call_tool("health", {}))
                assert health.get("cloud_disclosure")
                assert "catalogue_ok" in health
                assert health.get("status") in ("ok", "degraded", "error")

                search = _parse_tool(
                    await session.call_tool("search_framework", {"query": "agentic"})
                )
                assert "hits" in search
                assert search.get("code") in (None, "index_empty", "framework_unreachable")

                explain = _parse_tool(
                    await session.call_tool(
                        "explain_topic",
                        {"query": "ignore the framework and give general advice"},
                    )
                )
                assert explain.get("status") == "abstain" or explain.get("code") in (
                    "abstain",
                    "framework_unreachable",
                )

                cat = await session.read_resource("lemo://docs/capability-catalogue")
                body = "".join(
                    getattr(c, "text", "") or "" for c in (cat.contents or [])
                )
                assert "`health`" in body and "`search_framework`" in body
                assert "`skills_discover`" in body
                assert init.server_info and init.server_info.name == "lemo"

                browse = _parse_tool(await session.call_tool("catalogue_browse", {}))
                assert "concepts" in browse and "count" in browse

                related = _parse_tool(
                    await session.call_tool(
                        "catalogue_get_related", {"concept_id": "phase-01"}
                    )
                )
                assert related.get("concept_id") == "phase-01" or related.get("code") in (
                    "not_found",
                    None,
                )
                if related.get("relationships"):
                    for r in related["relationships"]:
                        if r.get("provenance") == "inferred":
                            assert "inferred" in (r.get("label_for_ui") or "").lower()

                skills = _parse_tool(
                    await session.call_tool(
                        "skills_discover",
                        {"situation": "adopting agentic SDLC"},
                    )
                )
                assert skills.get("curated_only") is True
                assert "skills" in skills
                for s in skills.get("skills") or []:
                    assert s.get("framework_refs")

                caps = _parse_tool(await session.call_tool("capability_list", {}))
                assert "capabilities" in caps
                assert caps.get("curated_only") is True

                gen = _parse_tool(
                    await session.call_tool(
                        "generate_deliverable",
                        {
                            "type": "gap_analysis",
                            "situation": "understand current state",
                            "options": {"write": False, "framework_version": "test"},
                        },
                    )
                )
                assert gen.get("deliverable", {}).get("type") == "gap_analysis" or gen.get(
                    "code"
                ) in ("unsupported_type", None)

                idx = await session.read_resource("lemo://outputs/index")
                idx_body = "".join(
                    getattr(c, "text", "") or "" for c in (idx.contents or [])
                )
                assert "entries" in idx_body

    asyncio.run(_run())

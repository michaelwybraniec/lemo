"""MCP stdio server — RAG tools + catalogue browse/related."""

from __future__ import annotations

import json
from typing import Any

from lemo.adapters.mcp_stdio.catalogue import TOOL_REGISTRY, catalogue_markdown
from lemo.adapters.mcp_stdio.prompts import (
    SITUATION_TO_SCOPE,
    discover_skills_for_situation_prompt,
    situation_to_scope_prompt,
)
from lemo.adapters.mcp_stdio.tools import McpToolHandlers
from lemo.branding import mcp_icons
from lemo.main import LemoApp, create_app

try:
    from mcp.server.mcpserver import MCPServer
except ImportError as exc:  # pragma: no cover
    raise SystemExit(
        "Install MCP extras: pip install 'lemo[mcp]' or pip install 'mcp>=1.0'"
    ) from exc


def build_handlers(app: LemoApp | None = None) -> McpToolHandlers:
    app = app or create_app()
    return McpToolHandlers(
        health=app.health,
        retrieval=app.retrieval,
        explain=app.explain,
        catalogue=app.catalogue,
        skills=app.skills,
        capabilities=app.capabilities,
        deliverables=app.deliverables,
        diagnostics=app.diagnostics,
    )


def create_server(handlers: McpToolHandlers | None = None) -> MCPServer:
    handlers = handlers or build_handlers()
    icons = mcp_icons()
    server = MCPServer(
        name="lemo",
        instructions=(
            "Lemo framework assistant. Use health, search_framework, explain_topic, "
            "catalogue_browse, catalogue_get_related, skills_discover, capability_list, "
            "generate_deliverable, validate_deliverable, and diagnostics. "
            "Do not invent framework content, skills, or unsupported capabilities."
        ),
        version="0.5.0",
        icons=icons or None,
    )

    _by_name = {t.name: t for t in TOOL_REGISTRY}

    @server.tool(name="health", description=_by_name["health"].description)
    def health() -> dict[str, Any]:
        return handlers.health_tool()

    @server.tool(
        name="search_framework",
        description=_by_name["search_framework"].description,
    )
    def search_framework(
        query: str,
        top_k: int = 8,
        path_prefix: str | None = None,
    ) -> dict[str, Any]:
        return handlers.search_framework(query, top_k=top_k, path_prefix=path_prefix)

    @server.tool(
        name="explain_topic",
        description=_by_name["explain_topic"].description,
    )
    def explain_topic(query: str, top_k: int = 8) -> dict[str, Any]:
        return handlers.explain_topic(query, top_k=top_k)

    @server.tool(
        name="catalogue_browse",
        description=_by_name["catalogue_browse"].description,
    )
    def catalogue_browse(
        type: str | None = None,
        manifest_kind: str | None = None,
        path_prefix: str | None = None,
    ) -> dict[str, Any]:
        return handlers.catalogue_browse(
            type=type, manifest_kind=manifest_kind, path_prefix=path_prefix
        )

    @server.tool(
        name="catalogue_get_related",
        description=_by_name["catalogue_get_related"].description,
    )
    def catalogue_get_related(concept_id: str) -> dict[str, Any]:
        return handlers.catalogue_get_related(concept_id)

    @server.tool(
        name="skills_discover",
        description=_by_name["skills_discover"].description,
    )
    def skills_discover(situation: str, top_k: int = 5) -> dict[str, Any]:
        return handlers.skills_discover(situation, top_k=top_k)

    @server.tool(
        name="capability_list",
        description=_by_name["capability_list"].description,
    )
    def capability_list() -> dict[str, Any]:
        return handlers.capability_list()

    @server.tool(
        name="generate_deliverable",
        description=_by_name["generate_deliverable"].description,
    )
    def generate_deliverable(
        type: str,
        situation: str,
        options: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        return handlers.generate_deliverable(type, situation, options)

    @server.tool(
        name="validate_deliverable",
        description=_by_name["validate_deliverable"].description,
    )
    def validate_deliverable(
        path: str | None = None,
        json_obj: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        return handlers.validate_deliverable(path=path, json_obj=json_obj)

    @server.tool(
        name="diagnostics",
        description=_by_name["diagnostics"].description,
    )
    def diagnostics() -> dict[str, Any]:
        return handlers.diagnostics_tool()

    @server.resource("lemo://health")
    def resource_health() -> str:
        return json.dumps(handlers.health_tool(), indent=2)

    @server.resource("lemo://docs/capability-catalogue")
    def resource_capability_catalogue() -> str:
        return catalogue_markdown()

    @server.resource("lemo://catalogue/{concept_id}")
    def resource_catalogue_concept(concept_id: str) -> str:
        return json.dumps(handlers.catalogue_get(concept_id), indent=2)

    @server.resource("lemo://outputs/index")
    def resource_outputs_index() -> str:
        return json.dumps(handlers.outputs_index(), indent=2)

    @server.prompt(name="situation_to_scope")
    def situation_to_scope(situation: str) -> str:
        return situation_to_scope_prompt(situation)

    @server.prompt(name="discover_skills_for_situation")
    def discover_skills_for_situation(situation: str) -> str:
        return discover_skills_for_situation_prompt(situation)

    _ = SITUATION_TO_SCOPE
    return server


def main() -> None:
    create_server().run(transport="stdio")


if __name__ == "__main__":
    main()

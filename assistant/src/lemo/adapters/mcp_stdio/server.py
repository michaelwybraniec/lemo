"""MCP stdio server — health, search_framework, explain_topic + catalogue resource."""

from __future__ import annotations

from typing import Any

from lemo.adapters.mcp_stdio.catalogue import TOOL_REGISTRY, catalogue_markdown
from lemo.adapters.mcp_stdio.prompts import SITUATION_TO_SCOPE, situation_to_scope_prompt
from lemo.adapters.mcp_stdio.tools import McpToolHandlers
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
    )


def create_server(handlers: McpToolHandlers | None = None) -> MCPServer:
    handlers = handlers or build_handlers()
    server = MCPServer(
        name="lemo",
        instructions=(
            "Lemo framework assistant (v0). Use health, search_framework, and "
            "explain_topic. Do not invent framework content outside retrieved evidence."
        ),
        version="0.2.0",
    )

    # Register from live TOOL_REGISTRY so catalogue cannot drift from server tools.
    _by_name = {t.name: t for t in TOOL_REGISTRY}

    @server.tool(
        name="health",
        description=_by_name["health"].description,
    )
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

    @server.resource("lemo://health")
    def resource_health() -> str:
        import json

        return json.dumps(handlers.health_tool(), indent=2)

    @server.resource("lemo://docs/capability-catalogue")
    def resource_catalogue() -> str:
        return catalogue_markdown()

    @server.prompt(name="situation_to_scope")
    def situation_to_scope(situation: str) -> str:
        return situation_to_scope_prompt(situation)

    # Keep prompt template accessible for non-MCP callers / tests
    _ = SITUATION_TO_SCOPE

    return server


def main() -> None:
    """Console entry: lemo-mcp — stdio transport."""
    create_server().run(transport="stdio")


if __name__ == "__main__":
    main()

"""MCP stdio server — health, search_framework, explain_topic."""

from __future__ import annotations

from typing import Any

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

    @server.tool(name="health", description="Return HealthReport (always callable).")
    def health() -> dict[str, Any]:
        return handlers.health_tool()

    @server.tool(
        name="search_framework",
        description="Hybrid search over framework index via RetrievalPort.",
    )
    def search_framework(
        query: str,
        top_k: int = 8,
        path_prefix: str | None = None,
    ) -> dict[str, Any]:
        return handlers.search_framework(query, top_k=top_k, path_prefix=path_prefix)

    @server.tool(
        name="explain_topic",
        description="Grounded explain; may abstain/partial/covered per Phase 2 policy.",
    )
    def explain_topic(query: str, top_k: int = 8) -> dict[str, Any]:
        return handlers.explain_topic(query, top_k=top_k)

    return server


def main() -> None:
    """Console entry: lemo-mcp — stdio transport."""
    create_server().run(transport="stdio")


if __name__ == "__main__":
    main()

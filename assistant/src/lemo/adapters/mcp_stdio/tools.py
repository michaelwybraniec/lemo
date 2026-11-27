"""MCP tool handlers — delegate only to application use cases (no direct DB)."""

from __future__ import annotations

from typing import Any

from lemo.adapters.mcp_stdio.catalogue import registry_names
from lemo.application.explain import ExplainService
from lemo.application.health import HealthService
from lemo.application.retrieval.search import RetrievalService


class McpToolHandlers:
    """Inbound adapters for health / search_framework / explain_topic."""

    def __init__(
        self,
        *,
        health: HealthService,
        retrieval: RetrievalService,
        explain: ExplainService,
    ) -> None:
        self.health = health
        self.retrieval = retrieval
        self.explain = explain

    def tool_names(self) -> tuple[str, ...]:
        return tuple(sorted(registry_names()))

    def health_tool(self) -> dict[str, Any]:
        return self.health.report().to_dict()

    def search_framework(
        self,
        query: str,
        *,
        top_k: int = 8,
        path_prefix: str | None = None,
    ) -> dict[str, Any]:
        filters: dict[str, Any] | None = None
        if path_prefix:
            filters = {"path_prefix": path_prefix}
        hits = self.retrieval.search(query, filters=filters, top_k=top_k)
        if not hits:
            return {
                "hits": [],
                "degraded": True,
                "code": "index_empty",
                "message": "No retrieval hits (empty index or no match)",
            }
        return {
            "hits": [h.to_dict() for h in hits],
            "degraded": False,
            "code": None,
            "message": None,
        }

    def explain_topic(self, query: str, *, top_k: int = 8) -> dict[str, Any]:
        return self.explain.explain_payload(query, top_k=top_k)

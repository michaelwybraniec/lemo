"""MCP tool handlers — delegate only to application use cases (no direct DB)."""

from __future__ import annotations

from typing import Any

from lemo.adapters.mcp_stdio.catalogue import registry_names
from lemo.application.catalogue.service import CatalogueService
from lemo.application.explain import ExplainService
from lemo.application.health import HealthService
from lemo.application.retrieval.search import RetrievalService
from lemo.application.skills.service import SkillsService


class McpToolHandlers:
    """Inbound adapters for health / search / explain / catalogue / skills tools."""

    def __init__(
        self,
        *,
        health: HealthService,
        retrieval: RetrievalService,
        explain: ExplainService,
        catalogue: CatalogueService | None = None,
        skills: SkillsService | None = None,
    ) -> None:
        self.health = health
        self.retrieval = retrieval
        self.explain = explain
        self.catalogue = catalogue or CatalogueService()
        self.skills = skills or SkillsService(retrieval=retrieval)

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
        if not self.health.framework_reachable():
            return {
                "hits": [],
                "degraded": True,
                "code": "framework_unreachable",
                "message": f"Framework path missing: {self.health.framework_path}",
            }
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
        if not self.health.framework_reachable():
            return {
                "status": "abstain",
                "code": "framework_unreachable",
                "claims": [],
                "sources": [],
                "gaps": [],
                "abstain_reason": f"Framework path missing: {self.health.framework_path}",
                "policy_version": "grounding-v0",
            }
        return self.explain.explain_payload(query, top_k=top_k)

    def catalogue_browse(
        self,
        *,
        type: str | None = None,
        manifest_kind: str | None = None,
        path_prefix: str | None = None,
    ) -> dict[str, Any]:
        filt: dict[str, Any] = {}
        if type:
            filt["type"] = type
        if manifest_kind:
            filt["manifest_kind"] = manifest_kind
        if path_prefix:
            filt["path_prefix"] = path_prefix
        concepts = self.catalogue.browse(filter=filt or None)
        return {"concepts": [c.to_dict() for c in concepts], "count": len(concepts)}

    def catalogue_get_related(self, concept_id: str) -> dict[str, Any]:
        concept = self.catalogue.get(concept_id)
        if concept is None:
            return {"code": "not_found", "concept_id": concept_id, "relationships": []}
        rels = self.catalogue.related(concept_id)
        return {
            "concept_id": concept_id,
            "relationships": [r.to_dict() for r in rels],
            "count": len(rels),
        }

    def catalogue_get(self, concept_id: str) -> dict[str, Any]:
        concept = self.catalogue.get(concept_id)
        if concept is None:
            return {"code": "not_found", "concept_id": concept_id}
        return concept.to_dict()

    def skills_discover(self, situation: str, *, top_k: int = 5) -> dict[str, Any]:
        skills = self.skills.discover(situation, top_k=top_k)
        return {
            "skills": [s.to_dict() for s in skills],
            "count": len(skills),
            "curated_only": True,
        }

"""MCP tool handlers — delegate only to application use cases (no direct DB)."""

from __future__ import annotations

from typing import Any

from lemo.adapters.mcp_stdio.catalogue import registry_names
from lemo.adapters.outputs_fs.store import OutputsFsStore
from lemo.application.capabilities.service import CapabilityService
from lemo.application.catalogue.service import CatalogueService
from lemo.application.deliverables.service import DeliverableService
from lemo.application.diagnostics.service import DiagnosticsService
from lemo.application.explain import ExplainService
from lemo.application.health import HealthService
from lemo.application.retrieval.search import RetrievalService
from lemo.application.skills.service import SkillsService


def _mcp_index_entry(entry: dict[str, Any]) -> dict[str, Any]:
    """Redact confidential entries for MCP (clarify 007)."""
    if entry.get("sensitivity") != "confidential":
        return entry
    return {
        "id": entry.get("id"),
        "type": entry.get("type"),
        "sensitivity": "confidential",
    }


class McpToolHandlers:
    """Inbound adapters for health / search / explain / catalogue / skills / deliverables."""

    def __init__(
        self,
        *,
        health: HealthService,
        retrieval: RetrievalService,
        explain: ExplainService,
        catalogue: CatalogueService | None = None,
        skills: SkillsService | None = None,
        capabilities: CapabilityService | None = None,
        deliverables: DeliverableService | None = None,
        diagnostics: DiagnosticsService | None = None,
    ) -> None:
        self.health = health
        self.retrieval = retrieval
        self.explain = explain
        self.catalogue = catalogue or CatalogueService()
        self.skills = skills or SkillsService(retrieval=retrieval)
        self.capabilities = capabilities or CapabilityService()
        self.deliverables = deliverables or DeliverableService(
            capabilities=self.capabilities,
            retrieval=retrieval,
        )
        self.diagnostics = diagnostics or DiagnosticsService(health=health)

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

    def capability_list(self) -> dict[str, Any]:
        caps = self.capabilities.list_enabled()
        return {
            "capabilities": [c.to_dict() for c in caps],
            "count": len(caps),
            "curated_only": True,
        }

    def generate_deliverable(
        self,
        type: str,
        situation: str,
        options: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        return self.deliverables.generate(
            type=type, situation=situation, options=options
        )

    def validate_deliverable(
        self,
        path: str | None = None,
        json_obj: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        return self.deliverables.validate(path=path, json_obj=json_obj).to_dict()

    def outputs_index(self) -> dict[str, Any]:
        store = getattr(self.deliverables, "outputs", None) or OutputsFsStore()
        entries = [_mcp_index_entry(e.to_dict()) for e in store.load_index()]
        return {
            "entries": entries,
            "count": len(entries),
            "confidential_mcp_policy": "redact",
        }

    def diagnostics_tool(self) -> dict[str, Any]:
        return self.diagnostics.report()

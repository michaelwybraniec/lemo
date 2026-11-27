"""ExplainTopic use case — search + ground; MCP explain_topic delegates here."""

from __future__ import annotations

from typing import Any

from lemo.application.retrieval.search import RetrievalService
from lemo.domain.grounding.models import GroundingResult
from lemo.domain.grounding.policy import GroundingService


class ExplainService:
    def __init__(
        self,
        *,
        retrieval: RetrievalService,
        grounding: GroundingService,
    ) -> None:
        self.retrieval = retrieval
        self.grounding = grounding

    def explain(self, query: str, *, top_k: int = 8) -> GroundingResult:
        hits = self.retrieval.search(query, top_k=top_k)
        return self.grounding.ground(query, hits=hits, top_k=top_k)

    def explain_payload(self, query: str, *, top_k: int = 8) -> dict[str, Any]:
        result = self.explain(query, top_k=top_k)
        payload = result.to_dict()
        if result.status == "abstain":
            payload["code"] = "abstain"
        elif not result.sources and result.status != "covered":
            payload["code"] = "index_empty"
        return payload

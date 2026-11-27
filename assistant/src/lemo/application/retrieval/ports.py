"""Port interfaces — contracts/retrieval-and-grounding.md."""

from __future__ import annotations

from typing import Protocol

from lemo.domain.grounding.models import GroundingResult
from lemo.domain.retrieval.models import IngestReport, RetrievalHit


class IngestPort(Protocol):
    def ingest(self, framework_root: str, *, full_rebuild: bool = False) -> IngestReport: ...


class RetrievalPort(Protocol):
    def search(
        self,
        query: str,
        *,
        filters: dict | None = None,
        top_k: int = 8,
    ) -> list[RetrievalHit]: ...


class GroundingPort(Protocol):
    def ground(
        self,
        query: str,
        *,
        hits: list[RetrievalHit] | None = None,
        top_k: int = 8,
    ) -> GroundingResult: ...

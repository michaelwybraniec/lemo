"""GroundingPort — covered / partial / abstain (clarify 2026-11-27)."""

from __future__ import annotations

import re

from lemo.application.retrieval.search import RetrievalService
from lemo.domain.grounding.models import Claim, GroundingResult
from lemo.domain.retrieval.models import RetrievalHit

_GENERAL = re.compile(
    r"\b(ignore the framework|general advice|advise generally|without the framework|outside the framework)\b",
    re.I,
)
_TOKEN = re.compile(r"[a-z0-9]{3,}", re.I)
_STOP = {
    "the",
    "and",
    "for",
    "what",
    "how",
    "when",
    "with",
    "from",
    "that",
    "this",
    "are",
    "is",
    "into",
    "about",
    "does",
    "work",
    "framework",
    "have",
    "been",
    "will",
    "can",
    "should",
}


def material_aspects(query: str) -> list[str]:
    """Split query into material aspects (heuristic)."""
    parts = re.split(r"\?|\band\b|;|\n|,", query, flags=re.I)
    aspects = [p.strip(" .") for p in parts if p.strip() and len(_keywords(p)) >= 2]
    return aspects or [query.strip()]


def _keywords(text: str) -> set[str]:
    return {t.lower() for t in _TOKEN.findall(text) if t.lower() not in _STOP}


class GroundingService:
    def __init__(self, retrieval: RetrievalService | None = None) -> None:
        self.retrieval = retrieval or RetrievalService()

    def ground(
        self,
        query: str,
        *,
        hits: list[RetrievalHit] | None = None,
        top_k: int = 8,
    ) -> GroundingResult:
        if _GENERAL.search(query):
            return GroundingResult(
                status="abstain",
                abstain_reason="Always abstain outside framework / general-advice requests (5.5–5.6)",
            )

        hits = hits if hits is not None else self.retrieval.search(query, top_k=top_k)
        if not hits:
            return GroundingResult(
                status="abstain",
                abstain_reason="Inadequate retrieval evidence or empty index",
            )

        hit_corpus = " ".join(h.text.lower() for h in hits)
        aspects = material_aspects(query)
        supported: list[str] = []
        gaps: list[str] = []
        for aspect in aspects:
            a_kw = _keywords(aspect)
            if not a_kw:
                supported.append(aspect)
                continue
            contentful = {k for k in a_kw if len(k) >= 5} or a_kw
            missing = {k for k in contentful if k not in hit_corpus}
            if missing:
                gaps.append(aspect)
            else:
                supported.append(aspect)

        # Wholly unsupported / OOD → abstain
        if not supported:
            return GroundingResult(
                status="abstain",
                sources=hits[:3],
                gaps=gaps,
                abstain_reason="No material aspect supported by retrieved evidence / outside coverage",
            )

        source_ids = [h.chunk_id for h in hits[:5]]
        claims = [
            Claim(
                text=f"Framework evidence addresses: {s[:200]}",
                kind="recommendation",
                source_chunk_ids=source_ids,
            )
            for s in supported
        ]
        if gaps:
            claims.append(
                Claim(
                    text="Assistant notes unsupported aspects as gaps (synthesis).",
                    kind="synthesis",
                    source_chunk_ids=[],
                )
            )

        if gaps:
            return GroundingResult(
                status="partial",
                claims=claims,
                sources=hits,
                gaps=gaps,
            )
        return GroundingResult(
            status="covered",
            claims=claims,
            sources=hits,
            gaps=[],
        )

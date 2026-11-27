"""Grounding-domain models (003 data-model)."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any

from lemo.domain.retrieval.models import RetrievalHit


@dataclass
class Claim:
    text: str
    kind: str  # requirement | recommendation | synthesis
    source_chunk_ids: list[str] = field(default_factory=list)


@dataclass
class GroundingResult:
    status: str  # covered | partial | abstain
    claims: list[Claim] = field(default_factory=list)
    sources: list[RetrievalHit] = field(default_factory=list)
    gaps: list[str] = field(default_factory=list)
    abstain_reason: str | None = None
    policy_version: str = "grounding-v0"

    def to_dict(self) -> dict[str, Any]:
        return {
            "status": self.status,
            "policy_version": self.policy_version,
            "claims": [asdict(c) for c in self.claims],
            "sources": [s.to_dict() for s in self.sources],
            "gaps": self.gaps,
            "abstain_reason": self.abstain_reason,
        }

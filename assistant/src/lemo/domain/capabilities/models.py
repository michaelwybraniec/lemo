"""Capability matrix domain models (006)."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any


@dataclass
class CapabilityDescriptor:
    id: str
    title: str
    enabled: bool
    evidence_refs: list[dict[str, Any] | str] = field(default_factory=list)
    refuse_reason: str | None = None
    deliverable_types: list[str] = field(default_factory=list)
    mcp_tool: str | None = None

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> CapabilityDescriptor:
        return cls(
            id=data["id"],
            title=data["title"],
            enabled=bool(data.get("enabled", False)),
            evidence_refs=list(data.get("evidence_refs") or []),
            refuse_reason=data.get("refuse_reason"),
            deliverable_types=list(data.get("deliverable_types") or []),
            mcp_tool=data.get("mcp_tool"),
        )

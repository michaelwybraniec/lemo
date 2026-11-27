"""Deliverable domain models (006)."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any


SENSITIVITY = frozenset({"public", "internal", "confidential"})
E2E_TYPES = frozenset({"gap_analysis"})


@dataclass
class Deliverable:
    id: str
    type: str
    title: str
    created_at: str
    framework_version: str
    sensitivity: str
    generator_version: str
    sources: list[dict[str, Any]]
    body: dict[str, Any]
    framework_commit: str | None = None
    claims_kind_summary: dict[str, int] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Deliverable:
        return cls(
            id=data["id"],
            type=data["type"],
            title=data["title"],
            created_at=data["created_at"],
            framework_version=data["framework_version"],
            sensitivity=data["sensitivity"],
            generator_version=data["generator_version"],
            sources=list(data.get("sources") or []),
            body=dict(data.get("body") or {}),
            framework_commit=data.get("framework_commit"),
            claims_kind_summary=dict(data.get("claims_kind_summary") or {}),
        )


@dataclass
class ValidationResult:
    ok: bool
    errors: list[dict[str, str]] = field(default_factory=list)
    warnings: list[dict[str, str]] = field(default_factory=list)
    grounding_ok: bool | None = None
    grounding_notes: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class OutputsIndexEntry:
    id: str
    type: str
    title: str
    created_at: str
    path_json: str
    path_md: str
    schema_id: str
    sensitivity: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> OutputsIndexEntry:
        return cls(
            id=data["id"],
            type=data["type"],
            title=data["title"],
            created_at=data["created_at"],
            path_json=data["path_json"],
            path_md=data["path_md"],
            schema_id=data["schema_id"],
            sensitivity=data["sensitivity"],
        )

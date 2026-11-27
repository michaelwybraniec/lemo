"""Catalogue & skills domain models (005 data-model)."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any


KIND_TO_TYPE = {
    "overview": "overview",
    "part": "domain",
    "dimension": "domain",
    "section": "practice",
    "phase": "process",
}


@dataclass
class CatalogueConcept:
    id: str
    type: str
    label: str
    source_path: str
    manifest_kind: str | None = None
    heading: str | None = None
    passage_excerpt: str | None = None
    framework_version: str | None = None
    metadata: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> CatalogueConcept:
        return cls(
            id=data["id"],
            type=data["type"],
            label=data["label"],
            source_path=data["source_path"],
            manifest_kind=data.get("manifest_kind"),
            heading=data.get("heading"),
            passage_excerpt=data.get("passage_excerpt"),
            framework_version=data.get("framework_version"),
            metadata=data.get("metadata") or {},
        )


@dataclass
class Relationship:
    id: str
    from_id: str
    to_id: str
    type: str
    provenance: str  # explicit | inferred
    label_for_ui: str
    evidence_path: str | None = None
    evidence_quote: str | None = None
    confidence: float | None = None

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Relationship:
        return cls(
            id=data["id"],
            from_id=data["from_id"],
            to_id=data["to_id"],
            type=data["type"],
            provenance=data["provenance"],
            label_for_ui=data["label_for_ui"],
            evidence_path=data.get("evidence_path"),
            evidence_quote=data.get("evidence_quote"),
            confidence=data.get("confidence"),
        )


@dataclass
class SkillEntry:
    id: str
    title: str
    purpose: str
    situations: list[str]
    framework_refs: list[dict[str, Any]]
    evidence_only: bool = True
    inputs: list[str] = field(default_factory=list)
    outputs: list[str] = field(default_factory=list)
    prerequisites: list[str] = field(default_factory=list)
    steps: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> SkillEntry:
        return cls(
            id=data["id"],
            title=data["title"],
            purpose=data["purpose"],
            situations=list(data.get("situations") or []),
            framework_refs=list(data.get("framework_refs") or []),
            evidence_only=bool(data.get("evidence_only", True)),
            inputs=list(data.get("inputs") or []),
            outputs=list(data.get("outputs") or []),
            prerequisites=list(data.get("prerequisites") or []),
            steps=list(data.get("steps") or []),
        )


@dataclass
class RebuildReport:
    concepts: int = 0
    relationships: int = 0
    code: str | None = None
    message: str | None = None
    output_dir: str = ""

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

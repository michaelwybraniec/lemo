"""CataloguePort / SkillsPort protocols."""

from __future__ import annotations

from typing import Protocol

from lemo.domain.catalogue.models import CatalogueConcept, RebuildReport, Relationship, SkillEntry


class CataloguePort(Protocol):
    def get(self, concept_id: str) -> CatalogueConcept | None: ...

    def browse(self, *, filter: dict | None = None) -> list[CatalogueConcept]: ...

    def related(self, concept_id: str) -> list[Relationship]: ...

    def rebuild(
        self,
        *,
        framework_root: str,
        inspection_dir: str | None = None,
    ) -> RebuildReport: ...


class SkillsPort(Protocol):
    def get(self, skill_id: str) -> SkillEntry | None: ...

    def list(self) -> list[SkillEntry]: ...

    def discover(self, situation_nl: str, *, top_k: int = 5) -> list[SkillEntry]: ...

    def validate(self, entry: SkillEntry) -> tuple[bool, str | None]: ...

"""JSON catalogue store — assistant/data/catalogue/*.json."""

from __future__ import annotations

import json
from pathlib import Path

from lemo.application.retrieval.paths import ASSISTANT_ROOT
from lemo.domain.catalogue.models import CatalogueConcept, Relationship, SkillEntry

DEFAULT_CATALOGUE_DIR = ASSISTANT_ROOT / "data" / "catalogue"


class CatalogueJsonStore:
    def __init__(self, root: str | Path | None = None) -> None:
        self.root = Path(root) if root else DEFAULT_CATALOGUE_DIR
        self.root.mkdir(parents=True, exist_ok=True)

    def _path(self, name: str) -> Path:
        return self.root / name

    def write_concepts(self, concepts: list[CatalogueConcept]) -> Path:
        path = self._path("concepts.json")
        path.write_text(
            json.dumps([c.to_dict() for c in concepts], indent=2) + "\n",
            encoding="utf-8",
        )
        return path

    def write_relationships(self, rels: list[Relationship]) -> Path:
        path = self._path("relationships.json")
        path.write_text(
            json.dumps([r.to_dict() for r in rels], indent=2) + "\n",
            encoding="utf-8",
        )
        return path

    def write_skills(self, skills: list[SkillEntry]) -> Path:
        path = self._path("skills.json")
        path.write_text(
            json.dumps([s.to_dict() for s in skills], indent=2) + "\n",
            encoding="utf-8",
        )
        return path

    def load_concepts(self) -> list[CatalogueConcept]:
        path = self._path("concepts.json")
        if not path.is_file():
            return []
        data = json.loads(path.read_text(encoding="utf-8"))
        return [CatalogueConcept.from_dict(x) for x in data]

    def load_relationships(self) -> list[Relationship]:
        path = self._path("relationships.json")
        if not path.is_file():
            return []
        data = json.loads(path.read_text(encoding="utf-8"))
        return [Relationship.from_dict(x) for x in data]

    def load_skills(self) -> list[SkillEntry]:
        path = self._path("skills.json")
        if not path.is_file():
            return []
        data = json.loads(path.read_text(encoding="utf-8"))
        return [SkillEntry.from_dict(x) for x in data]

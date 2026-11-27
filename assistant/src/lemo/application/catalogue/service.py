"""CatalogueService — rebuild + browse/related."""

from __future__ import annotations

from pathlib import Path

from lemo.adapters.catalogue_json.store import CatalogueJsonStore
from lemo.application.catalogue.rebuild import rebuild_catalogue
from lemo.application.retrieval.paths import ASSISTANT_ROOT
from lemo.domain.catalogue.models import CatalogueConcept, RebuildReport, Relationship

DEFAULT_FRAMEWORK = ASSISTANT_ROOT.parent / "framework"


class CatalogueService:
    def __init__(self, store: CatalogueJsonStore | None = None) -> None:
        self.store = store or CatalogueJsonStore()

    def rebuild(
        self,
        *,
        framework_root: str | Path | None = None,
        inspection_dir: str | Path | None = None,
    ) -> RebuildReport:
        fw = Path(framework_root) if framework_root else DEFAULT_FRAMEWORK
        concepts, rels, report = rebuild_catalogue(
            framework_root=fw,
            inspection_dir=inspection_dir,
        )
        if report.code == "seed_blocked":
            return report
        self.store.write_concepts(concepts)
        self.store.write_relationships(rels)
        report.output_dir = str(self.store.root)
        return report

    def get(self, concept_id: str) -> CatalogueConcept | None:
        for c in self.store.load_concepts():
            if c.id == concept_id:
                return c
        return None

    def browse(self, *, filter: dict | None = None) -> list[CatalogueConcept]:
        items = self.store.load_concepts()
        if not filter:
            return items
        out = items
        if "type" in filter:
            out = [c for c in out if c.type == filter["type"]]
        if "manifest_kind" in filter:
            out = [c for c in out if c.manifest_kind == filter["manifest_kind"]]
        if "path_prefix" in filter:
            prefix = str(filter["path_prefix"])
            out = [c for c in out if c.source_path.startswith(prefix)]
        return out

    def related(self, concept_id: str) -> list[Relationship]:
        return [
            r
            for r in self.store.load_relationships()
            if r.from_id == concept_id or r.to_id == concept_id
        ]

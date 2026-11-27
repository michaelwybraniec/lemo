"""Composition root — explicit wiring (no heavy DI)."""

from __future__ import annotations

from dataclasses import dataclass

from lemo.adapters.catalogue_json.store import CatalogueJsonStore
from lemo.adapters.mcp_stdio.catalogue import registry_names
from lemo.adapters.outputs_fs.store import OutputsFsStore
from lemo.adapters.sqlite.app_db import AppDatabase
from lemo.application.capabilities.service import CapabilityService
from lemo.application.catalogue.service import CatalogueService
from lemo.application.deliverables.service import DeliverableService
from lemo.application.diagnostics.service import DiagnosticsService
from lemo.application.explain import ExplainService
from lemo.application.health import HealthService
from lemo.application.retrieval.embeddings import Embedder
from lemo.application.retrieval.ingest import IngestService
from lemo.application.retrieval.search import RetrievalService
from lemo.application.skills.service import SkillsService
from lemo.application.updates.service import UpdateService
from lemo.domain.grounding.policy import GroundingService


@dataclass
class LemoApp:
    ingest: IngestService
    retrieval: RetrievalService
    grounding: GroundingService
    explain: ExplainService
    health: HealthService
    catalogue: CatalogueService
    skills: SkillsService
    capabilities: CapabilityService
    deliverables: DeliverableService
    diagnostics: DiagnosticsService
    updates: UpdateService
    app_db: AppDatabase
    embedder: Embedder


def create_app(
    *,
    index_dir: str | None = None,
    app_db_path: str | None = None,
    framework_path: str | None = None,
    catalogue_dir: str | None = None,
    outputs_dir: str | None = None,
) -> LemoApp:
    embedder = Embedder()
    ingest = IngestService(index_dir=index_dir, embedder=embedder)
    retrieval = RetrievalService(index_dir=index_dir, embedder=embedder)
    grounding = GroundingService(retrieval=retrieval)
    explain = ExplainService(retrieval=retrieval, grounding=grounding)
    app_db = AppDatabase(app_db_path)
    app_db.set_meta("bootstrapped", "1")
    health = HealthService(
        app_db=app_db,
        index_dir=index_dir,
        framework_path=framework_path,
        catalogue_names=registry_names(),
    )
    cat_store = CatalogueJsonStore(catalogue_dir) if catalogue_dir else CatalogueJsonStore()
    catalogue = CatalogueService(store=cat_store)
    skills = SkillsService(store=cat_store, retrieval=retrieval)
    capabilities = CapabilityService()
    deliverables = DeliverableService(
        capabilities=capabilities,
        retrieval=retrieval,
        grounding=grounding,
        outputs=OutputsFsStore(outputs_dir) if outputs_dir else OutputsFsStore(),
    )
    updates = UpdateService()
    diagnostics = DiagnosticsService(health=health, updates=updates)
    return LemoApp(
        ingest=ingest,
        retrieval=retrieval,
        grounding=grounding,
        explain=explain,
        health=health,
        catalogue=catalogue,
        skills=skills,
        capabilities=capabilities,
        deliverables=deliverables,
        diagnostics=diagnostics,
        updates=updates,
        app_db=app_db,
        embedder=embedder,
    )


if __name__ == "__main__":
    app = create_app()
    print(
        "lemo composition ok; sqlite_ok=",
        app.app_db.ok(),
        "model=",
        app.embedder.model_name,
        "health=",
        app.health.report().status,
    )

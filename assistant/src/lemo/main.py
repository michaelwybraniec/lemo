"""Composition root — explicit wiring (no heavy DI)."""

from __future__ import annotations

from dataclasses import dataclass

from lemo.adapters.sqlite.app_db import AppDatabase
from lemo.application.retrieval.embeddings import Embedder
from lemo.application.retrieval.ingest import IngestService
from lemo.application.retrieval.search import RetrievalService
from lemo.domain.grounding.policy import GroundingService


@dataclass
class LemoApp:
    ingest: IngestService
    retrieval: RetrievalService
    grounding: GroundingService
    app_db: AppDatabase
    embedder: Embedder


def create_app(
    *,
    index_dir: str | None = None,
    app_db_path: str | None = None,
) -> LemoApp:
    embedder = Embedder()
    ingest = IngestService(index_dir=index_dir, embedder=embedder)
    retrieval = RetrievalService(index_dir=index_dir, embedder=embedder)
    grounding = GroundingService(retrieval=retrieval)
    app_db = AppDatabase(app_db_path)
    app_db.set_meta("bootstrapped", "1")
    return LemoApp(
        ingest=ingest,
        retrieval=retrieval,
        grounding=grounding,
        app_db=app_db,
        embedder=embedder,
    )


if __name__ == "__main__":
    app = create_app()
    print("lemo composition ok; sqlite_ok=", app.app_db.ok(), "model=", app.embedder.model_name)

"""IngestPort implementation."""

from __future__ import annotations

import time
from datetime import datetime, timezone

from lemo.adapters.fs_framework.framework_reader import FrameworkReader
from lemo.adapters.sqlite.store import IndexStore
from lemo.application.retrieval.chunking import chunk_markdown
from lemo.application.retrieval.embeddings import Embedder
from lemo.application.retrieval.paths import index_root
from lemo.domain.retrieval.models import Chunk, IngestReport


class IngestService:
    def __init__(self, index_dir: str | None = None, embedder: Embedder | None = None) -> None:
        self.index_dir = index_root(index_dir)
        self.embedder = embedder or Embedder()
        self.store = IndexStore(self.index_dir)

    def ingest(self, framework_root: str, *, full_rebuild: bool = False) -> IngestReport:
        t0 = time.perf_counter()
        report = IngestReport(
            embedding_model=self.embedder.model_name,
            index_root=str(self.index_dir),
        )
        try:
            reader = FrameworkReader(framework_root)
        except FileNotFoundError as e:
            report.errors.append({"path": framework_root, "message": str(e)})
            report.duration_ms = int((time.perf_counter() - t0) * 1000)
            return report

        if full_rebuild:
            self.store.wipe()

        files = reader.iter_markdown()
        report.files_seen = len(files)
        now = datetime.now(timezone.utc).isoformat()

        for f in files:
            try:
                prev = self.store.get_file_hash(f.path)
                if prev == f.content_hash and not full_rebuild:
                    continue
                report.files_changed += 1
                self.store.delete_chunks_for_path(f.path)
                pieces = chunk_markdown(f.path, f.text)
                meta = reader.meta_for(f.path)
                texts = [p["text"] for p in pieces]
                embeddings = self.embedder.embed(texts) if texts else []
                for piece, emb in zip(pieces, embeddings, strict=True):
                    chunk = Chunk(
                        id=piece["id"],
                        path=f.path,
                        heading_path=piece["heading_path"],
                        text=piece["text"],
                        token_estimate=piece["token_estimate"],
                        ordinal=piece["ordinal"],
                        embedding_model=self.embedder.model_name,
                        chroma_id=piece["id"],
                        parent_context=piece.get("parent_context"),
                        manifest_id=meta.get("id"),
                        kind=meta.get("kind"),
                    )
                    self.store.insert_chunk(chunk, emb)
                    report.chunks_upserted += 1
                self.store.upsert_file(f.path, f.content_hash, now)
            except Exception as e:  # noqa: BLE001 — collect per-file errors
                report.errors.append({"path": f.path, "message": str(e)})

        self.store.commit()
        report.duration_ms = int((time.perf_counter() - t0) * 1000)
        return report

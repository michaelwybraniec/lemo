"""RetrievalPort — vector + FTS5 fused via RRF."""

from __future__ import annotations

import json

from lemo.adapters.chroma.search import vector_search
from lemo.adapters.chroma.store import ChromaFacade
from lemo.adapters.sqlite.search import keyword_search
from lemo.adapters.sqlite.store import IndexStore
from lemo.application.retrieval.embeddings import Embedder
from lemo.application.retrieval.paths import index_root
from lemo.domain.retrieval.models import RetrievalHit

RRF_K = 60


def rrf_fuse(
    vector_ranked: list[tuple[str, float]],
    keyword_ranked: list[tuple[str, float]],
    *,
    k: int = RRF_K,
) -> dict[str, float]:
    scores: dict[str, float] = {}
    for rank, (cid, _) in enumerate(vector_ranked, start=1):
        scores[cid] = scores.get(cid, 0.0) + 1.0 / (k + rank)
    for rank, (cid, _) in enumerate(keyword_ranked, start=1):
        scores[cid] = scores.get(cid, 0.0) + 1.0 / (k + rank)
    return scores


class RetrievalService:
    def __init__(self, index_dir: str | None = None, embedder: Embedder | None = None) -> None:
        self.index_dir = index_root(index_dir)
        self.embedder = embedder or Embedder()
        self.store = IndexStore(self.index_dir)
        self.chroma = ChromaFacade(self.store)

    def search(
        self,
        query: str,
        *,
        filters: dict | None = None,
        top_k: int = 8,
    ) -> list[RetrievalHit]:
        if self.store.chunk_count() == 0:
            return []

        v = vector_search(self.chroma, self.embedder, query, top_k=max(top_k * 3, 20))
        kw = keyword_search(self.store, query, top_k=max(top_k * 3, 20))
        fused = rrf_fuse(v, kw)
        v_scores = dict(v)
        kw_scores = dict(kw)

        rows = {r["id"]: r for r in self.store.all_chunks_with_embeddings()}
        hits: list[RetrievalHit] = []
        for cid, score in sorted(fused.items(), key=lambda x: x[1], reverse=True):
            row = rows.get(cid)
            if not row:
                continue
            if filters and not self._match_filters(row, filters):
                continue
            hits.append(
                RetrievalHit(
                    chunk_id=cid,
                    text=row["text"],
                    score_fused=score,
                    score_vector=v_scores.get(cid),
                    score_keyword=kw_scores.get(cid),
                    path=row["path"],
                    heading_path=json.loads(row["heading_path"]),
                    parent_context=row["parent_context"],
                    manifest_id=row["manifest_id"],
                    official_or_local="official",
                )
            )
            if len(hits) >= top_k:
                break
        return hits

    def close(self) -> None:
        self.store.close()

    def _match_filters(self, row, filters: dict) -> bool:
        prefix = filters.get("path_prefix")
        if prefix:
            p = row["path"]
            # allow framework/ prefix or relative
            if not (p.startswith(prefix) or f"framework/{p}".startswith(prefix) or prefix.rstrip("/") in p):
                # also match if prefix is like framework/part-03 and path is part-03/...
                clean = prefix.replace("framework/", "").lstrip("/")
                if not p.startswith(clean):
                    return False
        mid = filters.get("manifest_id")
        if mid and row["manifest_id"] != mid:
            return False
        kind = filters.get("kind")
        if kind and row["kind"] != kind:
            return False
        # official_or_local ignored until detector exists
        return True

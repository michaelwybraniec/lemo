"""Vector store facade — embeddings persist via IndexStore; chroma/ dir reserved."""

from __future__ import annotations

from pathlib import Path

from lemo.adapters.sqlite.store import IndexStore
from lemo.application.retrieval.embeddings import cosine


class ChromaFacade:
    """Phase 2: cosine over stored vectors under index/chroma marker + sqlite blobs."""

    def __init__(self, index: IndexStore) -> None:
        self.index = index
        Path(index.root / "chroma" / ".keep").touch(exist_ok=True)

    def search(self, query_vec: list[float], top_k: int = 20) -> list[tuple[str, float]]:
        scored: list[tuple[str, float]] = []
        import json

        for row in self.index.all_chunks_with_embeddings():
            emb = json.loads(row["embedding_json"])
            scored.append((row["id"], cosine(query_vec, emb)))
        scored.sort(key=lambda x: x[1], reverse=True)
        return scored[:top_k]

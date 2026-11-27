"""Vector search adapter."""

from __future__ import annotations

from adapters.outbound_chroma.store import ChromaFacade
from application.retrieval.embeddings import Embedder


def vector_search(
    facade: ChromaFacade, embedder: Embedder, query: str, top_k: int = 20
) -> list[tuple[str, float]]:
    vec = embedder.embed([query])[0]
    return facade.search(vec, top_k=top_k)

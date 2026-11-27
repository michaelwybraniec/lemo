"""FTS5 keyword search adapter."""

from __future__ import annotations

from adapters.outbound_fts.store import IndexStore


def keyword_search(store: IndexStore, query: str, top_k: int = 20) -> list[tuple[str, float]]:
    rows = store.fts_search(query, limit=top_k)
    # bm25: lower is better → convert to descending score
    out: list[tuple[str, float]] = []
    for i, row in enumerate(rows):
        rank = float(row["rank"]) if row["rank"] is not None else float(i)
        score = 1.0 / (1.0 + abs(rank))
        out.append((row["id"], score))
    return out

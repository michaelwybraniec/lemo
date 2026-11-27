# ADR-0001: Embeddings and keyword search (Phase 2)

**Status:** Accepted (provisional defaults confirmed by minimum eval fixtures)  
**Date:** 2026-11-27  
**Speckit:** `003-rag-grounding` · AWP **3.4**

## Context

Phase 2 needs local hybrid retrieval (vector + keyword) without writing to `framework/`. Clarify 2026-11-27 required ADR only after the contract minimum eval fixture set passes.

## Decision

| Concern | Choice | Notes |
|---------|--------|-------|
| Embeddings | Prefer `all-MiniLM-L6-v2` via sentence-transformers when installed; **runtime default** `hashing-bow-v0` (deterministic hashing BoW, dim 384) so CI/offline works without model download | Field `embedding_model` records which was used |
| Keyword | SQLite **FTS5** in `assistant/data/index/lemo.sqlite` | Same DB as ingest cursor |
| Fusion | **RRF** equal weight (`k=60`) | `score_fused` |
| Index root | `assistant/data/index/` (gitignored) | Chroma dir reserved; vectors stored alongside FTS for v1 |
| Surface | Ports + thin CLI `lemo-rag` | ingest / search / ground |

## Consequences

- Eval fixtures (`ret-known-practice`, `gnd-*`) pass with hashing-bow-v0 + FTS5 + RRF.
- Installing optional `minilm` extra upgrades embedding quality without schema change.
- OQ 6.1–6.2 move to provisional-confirmed; re-open only if eval regresses on MiniLM swap.

## Alternatives considered

- Remote embedding API — rejected (local-first, privacy).
- BM25-only / vector-only — rejected (hybrid locked).
- Weighted score blend — deferred; RRF avoids calibration.

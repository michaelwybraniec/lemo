# Research: Ingest, RAG, and Grounding (003) — excellent define

**Date**: 2026-11-27 (plan refresh post-clarify)  
**Design:** `assistant/base.md` §5, §6 · Tracker: [`../OPEN-QUESTIONS.md`](../OPEN-QUESTIONS.md)

## Locked (do not reopen without base.md)

- Hybrid, metadata-aware, hierarchical RAG; ChromaDB; Markdown SoT
- Always abstain outside framework (Q2); no general-knowledge mode
- Framework RO; assistant-only writes; Speckit define / AWP ship

## Clarify decisions (2026-11-27)

### Decision: Covered vs partial
- **Decision:** `covered` only when **all material aspects** of the query are supported; otherwise `partial` with gaps listed (or `abstain` if inadequate / out-of-framework).
- **Rationale:** Prevents “≥1 hit ⇒ covered”; aligns eval SC-001 with testable aspect coverage.
- **Alternatives considered:** ≥1 hit = covered; v1 never emit covered; score-threshold-only covered.

### Decision: Hybrid fusion
- **Decision:** Reciprocal Rank Fusion (RRF) over vector + FTS5 ranks, **equal weight** in v1; `score_fused` = RRF score.
- **Rationale:** Avoids calibrating MiniLM vs FTS5 raw scores; standard hybrid default.
- **Alternatives considered:** Weighted linear blend; vector-first then FTS; keyword-first then vector.

### Decision: Index location
- **Decision:** Persist under **`assistant/data/index/`** (gitignored); wipe/full rebuild via CLI.
- **Rationale:** Durable local index without polluting `framework/` / `presentation/`.
- **Alternatives considered:** Ephemeral temp only; absolute path outside repo; default+override.

### Decision: Operator surface
- **Decision:** Library **ports + thin CLI** for ingest / search / ground (quickstart-runnable).
- **Rationale:** Operators and CI can verify without ad-hoc scripts; MCP/HTTP deferred.
- **Alternatives considered:** Library-only; ports+CLI+HTTP; pytest-as-only surface.

### Decision: ADR-0001 / OQ 6.1–6.2 lock
- **Decision:** Write ADR and confirm 6.1–6.2 **only after** contract minimum eval fixtures pass with chosen defaults.
- **Rationale:** Avoid locking unproven embedding/keyword choices; keep provisional until evidence.
- **Alternatives considered:** Lock at implement start; defer ADR to Phase 7; human demo without fixtures.

## Grounding policy defaults (§5.1–5.4) — provisional

| OQ | Provisional default | Confirm when |
|----|---------------------|--------------|
| 5.1 Sufficient evidence | Non-abstain needs ≥1 passage with overlapping claim span, score/rank above floor, path+heading present. **`covered` vs `partial`:** covered only if **all material aspects** supported; else partial with gaps | Eval false-positive rate |
| 5.2 Conflicts | Present both sides with sources; label “ambiguous/conflicting”; do not pick a winner silently | Inspection finds real conflicts |
| 5.3 Synthesis label | Always label assistant synthesis vs explicit requirement vs framework recommendation | Prompt + response schema tests |
| 5.4 Citations | **Always** attach sources when any framework claim is made; abstention needs no fake sources | UX review |
| 5.5–5.6 | Outside framework → abstain even if user asks for general advice | Locked |

Response shape (application DTO): `{ status: covered|partial|abstain, claims[], sources[], gaps?, abstain_reason?, policy_version }`.

## Retrieval options (§6.1–6.8) — provisional defaults

| OQ | Options | Provisional default | Reject unless |
|----|---------|---------------------|---------------|
| 6.1 Embedding | A. `sentence-transformers` all-MiniLM-L6-v2 · B. nomic-embed-text · C. remote API | **A** (local, small, MIT-friendly) | Eval shows poor recall on framework jargon |
| 6.2 Keyword | A. Chroma metadata + BM25 · B. SQLite FTS5 · C. Whoosh | **B FTS5** + **RRF** equal weight with vector | FTS5 ops cost too high on target OS |
| 6.3 Chunking | A. Heading-bounded · B. Fixed tokens · C. Hybrid heading then split | **C** heading-first, max ~512–1024 tokens, 64 overlap | Eval shows atypical heading density |
| 6.4 Filters | path prefix, MANIFEST id/kind, domain/part, official vs local | Enable from 002 inventory / MANIFEST | — |
| 6.5 Rerank | none / cross-encoder | **none** for v1 | Eval proves need |
| 6.6 Reindex | content hash per file; incremental upsert | Hash + mtime; full rebuild CLI flag | — |
| 6.7 Eval | golden Q→paths; abstain negatives; partials; covered | Seed in `assistant/docs/evaluation/` + pytest | — |
| 6.8 Evidence to Claude | text, path, heading, parent, score, official/local, framework version | Full provenance; truncate body by token budget | — |

## Out of scope this phase

MCP server productisation, catalogue product UI, deliverables, Docker matrix, Graph RAG.

## ADR at ship

Write `assistant/docs/adr/ADR-0001-embeddings-and-keyword.md` **only after** the contract **minimum eval fixture set** passes with the chosen defaults.

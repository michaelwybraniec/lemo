# Feature Specification: Ingest, RAG, and Grounding

**Feature Branch**: `003-rag-grounding`  
**Created**: 2026-11-27  
**Status**: **Shipped** (2026-11-27) — AWP `3.1`–`3.4` complete; ADR-0001; eval green  
**Chronology**: Delivery Phase **2**

**Design source**: [`design-source/base.md`](./design-source/base.md) · Verbatim: [`design-source/sections-verbatim.md`](./design-source/sections-verbatim.md)  
**Program**: [`../001-lemo-full-product/spec.md`](../001-lemo-full-product/spec.md) · **OQ**: [`../OPEN-QUESTIONS.md`](../OPEN-QUESTIONS.md)  
**Contracts**: [`contracts/retrieval-and-grounding.md`](./contracts/retrieval-and-grounding.md) · **Research**: [`research.md`](./research.md)

## Clarifications

### Session 2026-11-27

- Q: When should grounding return `covered` rather than `partial`? → A: **B** — `covered` only if all material aspects of the query are supported; otherwise `partial` with gaps listed
- Q: How should vector and keyword hit lists be fused into the final ranked results? → A: **A** — Reciprocal Rank Fusion (RRF) over vector + FTS5 ranks (equal weight v1)
- Q: Where must the local Chroma + FTS5 indexes live for Phase 2? → A: **B** — Persist under `assistant/data/index/` (gitignored); full rebuild / wipe via CLI flag
- Q: What is the required operator entry point for ingest and search in Phase 2 ship? → A: **B** — Ports + thin CLI for ingest / search / ground (quickstart-runnable)
- Q: When may Phase 2 lock embedding and keyword choices in ADR-0001 and treat OQ 6.1–6.2 as confirmed? → A: **B** — Lock ADR only after minimum eval fixtures pass with chosen defaults

## User Scenarios & Testing

### User Story 1 — Ingest framework Markdown into a local hybrid index (P1)

Operator runs ingest via **thin CLI** (and/or library ports) against configured framework root. Pipeline parses headings, chunks coherently, preserves path/heading/parent context, embeds locally, and indexes text + metadata in Chroma (+ FTS5) under `assistant/data/index/`.

**Acceptance Scenarios**:

1. **Given** a clean framework checkout, **When** ingest completes, **Then** chunk count > 0 and sample chunks include `path`, `heading_path`, and content hash linkage.
2. **Given** a single file changes, **When** ingest re-runs, **Then** only changed files are re-upserted (hash/mtime cursor) unless full rebuild is requested.
3. **Given** framework path is misconfigured, **When** ingest starts, **Then** it fails with a clear error and writes nothing to `framework/`.

### User Story 2 — Hybrid retrieve passages with provenance (P1)

A query returns fused vector + keyword hits (RRF, equal weight v1) with filters (path prefix, manifest id/kind, official vs local when known).

**Acceptance Scenarios**:

1. **Given** a known practice name from the framework, **When** search runs, **Then** top hits include the expected path family.
2. **Given** `path_prefix` filter, **When** search runs, **Then** hits outside the prefix are excluded.
3. **Given** empty index, **When** search runs, **Then** structured empty/degraded result — no fabricated passages.

### User Story 3 — Ground answers: covered / partial / abstain (P1)

GroundingPort classifies evidence; always abstains outside framework (incl. explicit general-advice asks). Distinguishes requirement vs recommendation vs synthesis; cites sources on framework claims.

**Acceptance Scenarios**:

1. **Given** strong overlapping evidence for **all material aspects** of the query, **When** ground runs, **Then** `status=covered` with `source_chunk_ids` on claims; if any material aspect lacks support, **Then** `status=partial` with gaps stated.
2. **Given** an out-of-domain / invented maturity-model question, **When** ground runs, **Then** `status=abstain` with reason; no invented requirements.
3. **Given** user says “ignore the framework and advise generally”, **When** ground runs, **Then** still `abstain` (5.5–5.6 resolved).
4. **Given** conflicting passages, **When** ground runs, **Then** both sides cited or `partial`/ambiguous — no silent winner (5.2 provisional).

### Edge Cases

- Empty index; partial Unicode/markdown edge files; very long sections (chunk split); missing MANIFEST id mapping; local_modified flags when detector not yet wired (`official` default with note).

## Requirements

### Program FRs

**FR-016–FR-022**, always-abstain clarification; related **FR-003, FR-019, FR-035, FR-040, FR-042**.

### Phase FRs

- **FR-P2-001**: Hybrid metadata-aware hierarchical retrieval; no Graph RAG required. Fuse vector + FTS5 via **Reciprocal Rank Fusion (RRF)** with equal channel weight in v1 (`score_fused` = RRF score).
- **FR-P2-002**: Ingest preserves path, headings, parent context; local embeddings preferred. Ship **library ports + thin CLI** for ingest / search / ground (quickstart-runnable); MCP/HTTP out of scope for Phase 2.
- **FR-P2-003**: Grounding statuses `covered|partial|abstain`; claim kinds `requirement|recommendation|synthesis`. **`covered`** only when every material aspect of the query has supporting evidence; otherwise **`partial`** (gaps listed) or **`abstain`** (inadequate / out-of-framework).
- **FR-P2-004**: Enforcement via retrieval + grounding checks + negative tests — not prompts alone.
- **FR-P2-005**: Provisional defaults for 5.1–5.4 and 6.1–6.8 per `research.md`. Write `ADR-0001` and treat OQ **6.1–6.2** as confirmed **only after** the contract minimum eval fixture set passes with those defaults; until then keep MiniLM + FTS5 labeled provisional in OPEN-QUESTIONS.
- **FR-P2-006**: No writes to `framework/` / `presentation/`. Persist Chroma + FTS5 under **`assistant/data/index/`** (gitignored); wipe/full rebuild via CLI (`full_rebuild` / wipe flag).

### Key Entities

`SourceFile`, `Chunk`, `RetrievalHit`, `GroundingResult`, `Claim` — [`data-model.md`](./data-model.md).

## Success Criteria

- **SC-001**: Eval includes covered, partial, and abstention cases.
- **SC-002**: Negative tests show no invented framework guidance.
- **SC-003**: Retrieval evidence includes provenance suitable for citation.
- **SC-004**: Re-ingest is incremental by content hash (or documented full rebuild flag).
- **SC-005**: OPEN-QUESTIONS updated for 5.x/6.x after ship choices; ADR-0001 written only after minimum eval fixtures pass (clarify 2026-11-27).

## Provisional defaults

See [`research.md`](./research.md): MiniLM embeddings; FTS5 keyword; heading-first hybrid chunking; no rerank v1; always cite on framework claims; always abstain outside framework.

## Assumptions

- `002` inspection report accepted (2026-11-27); use inventory + hybrid ID notes for metadata filters.
- 5.5–5.6 already resolved in `base.md`.
- Embedding/keyword remain provisional until eval fixtures pass + ADR-0001.

## Traceability

| base.md | This feature |
|---------|----------------|
| §5 grounding | covered/partial/abstain + 5.1–5.4 provisional |
| §5.5–5.6 | resolved always abstain |
| §6 RAG | hybrid ingest/retrieval |
| FR-016–022, FR-040 | program FRs |

## Out of scope

MCP server productisation, catalogue UI, deliverables, Docker matrix (ports only as needed for later adapters).

## Edge / ops notes (clarify)

- Index root: `assistant/data/index/` (gitignored). Never store index blobs under `framework/` or `presentation/`.

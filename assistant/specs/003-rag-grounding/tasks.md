# Tasks: Ingest, RAG, and Grounding (003)

**Input**: Design documents from `specs/003-rag-grounding/`  
**Prerequisites**: plan.md, spec.md (clarify complete), research.md, data-model.md, contracts/  
**Design reference**: `assistant/base.md`  
**Workflow**: Speckit **defines**; ship with **AWP** (`awp next`) only — no `/speckit-implement`.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no incomplete dependencies)
- **[Story]**: US1 / US2 / US3 from spec.md
- Include exact file paths

## Speckit ↔ AWP map

| Speckit | AWP card | Status |
|---------|----------|--------|
| T001–T003 | define | done / verify |
| T004–T007, T010–T015 | **3.1** | pending |
| T016–T021 | **3.2** | pending |
| T022–T026 | **3.3** | pending |
| T030–T035 | **3.4** | pending |
| Parent rollup | **3.0** | when children done |

Detailed AWP split:
- **3.1** ← T004–T007, T010–T015 (foundation + US1 ingest + CLI ingest)
- **3.2** ← T016–T021 (US2 RRF retrieval + CLI search)
- **3.3** ← T022–T026 (US3 grounding covered/partial/abstain + CLI ground)
- **3.4** ← T030–T035 (eval fixtures → ADR-0001 → OQ → SC → handoff)

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Feature define pack + active feature pointer

- [x] T001 Confirm active feature `specs/003-rag-grounding` in `assistant/.specify/feature.json`
- [x] T002 Author/refresh `specs/003-rag-grounding/plan.md`, `research.md`, `data-model.md`, `quickstart.md`, `contracts/retrieval-and-grounding.md` (post-clarify 2026-11-27)
- [x] T003 [P] Ensure AWP Phase 2 tasks cite Speckit `003` and `assistant/base.md` under `assistant/agentic-sdlc/backlog-lemo/pro/tasks/planned/` (re-verify after this tasks refresh)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Layout, deps, port stubs, index root — MUST complete before US1–US3  
**⚠️ CRITICAL**: No story implementation until dirs + ports exist  
**AWP**: **3.1** (with US1)

- [x] T004 Confirm Speckit `002` accepted (`assistant/docs/framework-inspection.md` Status Accepted) before relying on inventory metadata
- [x] T005 Create directories from plan: `assistant/src/application/retrieval/`, `assistant/src/domain/grounding/`, `assistant/src/adapters/outbound_chroma/`, `assistant/src/adapters/outbound_fts/`, `assistant/src/adapters/outbound_fs/`, `assistant/src/cli/`, `assistant/data/index/` (gitignored), `assistant/docs/evaluation/`, `assistant/tests/evaluation/`
- [x] T006 [P] Add Python project deps for ingest/RAG (ChromaDB, sentence-transformers, SQLite) in `assistant/pyproject.toml` or `assistant/requirements.txt`
- [x] T007 [P] Define port interfaces `IngestPort` / `RetrievalPort` / `GroundingPort` matching `specs/003-rag-grounding/contracts/retrieval-and-grounding.md` under `assistant/src/application/retrieval/ports.py` (or equivalent)

**Checkpoint**: Foundation ready — US1 can start

---

## Phase 3: User Story 1 — Ingest framework Markdown (P1) 🎯 MVP

**Goal**: Operator ingests framework Markdown into Chroma + FTS5 under `assistant/data/index/` with path/heading/parent + hash incremental upsert  
**Independent Test**: CLI/port ingest → `chunks_upserted > 0`; sample chunk has `path`, `heading_path`; re-ingest only changed files; no writes under `framework/`  
**AWP**: **3.1**

- [x] T010 [P] [US1] Implement `SourceFile` + `Chunk` models per `specs/003-rag-grounding/data-model.md` in `assistant/src/domain/retrieval/models.py` (or `…/application/retrieval/models.py`)
- [x] T011 [US1] Implement RO filesystem adapter reading configured framework root in `assistant/src/adapters/outbound_fs/framework_reader.py` (fail clear if misconfigured; never write under `framework/`)
- [x] T012 [US1] Implement Chroma + SQLite FTS5 stores under `assistant/data/index/chroma/` and `assistant/data/index/lemo.sqlite` in `assistant/src/adapters/outbound_chroma/` and `assistant/src/adapters/outbound_fts/`
- [x] T013 [US1] Implement `IngestPort.ingest(framework_root, *, full_rebuild=False)` with heading-first hybrid chunking, content-hash cursor, MANIFEST id when available — `assistant/src/application/retrieval/ingest.py`
- [x] T014 [US1] Expose thin CLI `ingest` command wrapping IngestPort in `assistant/src/cli/rag.py` (or `assistant/src/cli/__main__.py`) per contract
- [x] T015 [P] [US1] Add ingest smoke test asserting `chunks_upserted > 0` and provenance fields in `assistant/tests/evaluation/test_ingest_smoke.py`

**Checkpoint**: US1 MVP — ingest demonstrable via CLI

---

## Phase 4: User Story 2 — Hybrid retrieve with provenance (P1)

**Goal**: Search returns RRF-fused vector + FTS5 hits with provenance and filters  
**Independent Test**: Known practice query → expected path family; `path_prefix` excludes outsiders; empty index → empty/degraded (no fabricated passages)  
**AWP**: **3.2**

- [x] T016 [P] [US2] Implement `RetrievalHit` model (`score_fused` = RRF) in `assistant/src/domain/retrieval/models.py`
- [x] T017 [US2] Implement vector search adapter against Chroma in `assistant/src/adapters/outbound_chroma/search.py`
- [x] T018 [P] [US2] Implement FTS5 keyword search in `assistant/src/adapters/outbound_fts/search.py`
- [x] T019 [US2] Implement `RetrievalPort.search` with **RRF equal-weight** fusion + filters (`path_prefix`, `manifest_id`, `kind`, `official_or_local`) in `assistant/src/application/retrieval/search.py`
- [x] T020 [US2] Expose thin CLI `search` in `assistant/src/cli/rag.py`
- [x] T021 [P] [US2] Add fixture `ret-known-practice` under `assistant/docs/evaluation/` + test in `assistant/tests/evaluation/test_retrieval.py`

**Checkpoint**: US2 retrieval demonstrable via CLI

---

## Phase 5: User Story 3 — Ground covered / partial / abstain (P1)

**Goal**: GroundingPort returns covered only when all material aspects supported; else partial+gaps or abstain; always abstain outside framework / general-advice asks  
**Independent Test**: Full-aspect → `covered`; incomplete → `partial` + `gaps`; OOD + general-advice → `abstain`; no invented `requirement` without sources  
**AWP**: **3.3**

- [x] T022 [P] [US3] Implement `Claim` + `GroundingResult` (incl. `gaps[]`) per data-model in `assistant/src/domain/grounding/models.py`
- [x] T023 [US3] Implement `GroundingPort.ground` with covered/partial/abstain + claim kinds in `assistant/src/domain/grounding/policy.py` (or `assistant/src/application/retrieval/ground.py`)
- [x] T024 [US3] Encode provisional policy 5.1–5.4 + locked 5.5–5.6 always-abstain in `assistant/src/domain/grounding/policy.py` with unit tests in `assistant/tests/evaluation/test_grounding_policy.py`
- [x] T025 [US3] Expose thin CLI `ground` in `assistant/src/cli/rag.py`
- [x] T026 [P] [US3] Add fixtures `gnd-covered`, `gnd-partial`, `gnd-abstain-ood`, `gnd-abstain-general-ask`, `gnd-no-invent` under `assistant/docs/evaluation/` + tests in `assistant/tests/evaluation/test_grounding.py`

**Checkpoint**: US3 grounding demonstrable via CLI; negatives green

---

## Phase 6: Polish & Cross-Cutting

**Purpose**: Eval gate → ADR → OQ → SC → handoff  
**AWP**: **3.4**

- [ ] T030 Run full minimum eval set from `contracts/retrieval-and-grounding.md` via `assistant/tests/evaluation/` (must be green before ADR)
- [ ] T031 Write `assistant/docs/adr/ADR-0001-embeddings-and-keyword.md` **only after** T030 passes; keep MiniLM+FTS5 provisional in OPEN-QUESTIONS until then
- [ ] T032 Update `assistant/specs/OPEN-QUESTIONS.md` notes/status for 5.x/6.x from ship evidence (no mass-close without evidence)
- [ ] T033 [P] Meet SC-001–SC-005 in `specs/003-rag-grounding/spec.md`; tick boxes in `specs/003-rag-grounding/checklists/requirements.md` when evidenced
- [ ] T034 Confirm `git status -- framework presentation` shows no Phase 2 writes; update quickstart verify notes in `specs/003-rag-grounding/quickstart.md` if CLI names differ
- [ ] T035 Handoff notes for Speckit `004` in `specs/SPECS.md` (or feature Activity); mark AWP Phase 2 complete; set `assistant/.specify/feature.json` to `specs/004-mcp-hex-core` only when 3.0–3.4 done

---

## Dependencies & Execution Order

### Phase Dependencies

- Setup (T001–T003) → Foundational (T004–T007) → US1 → US2 → US3 → Polish
- US2 needs ingest index (US1); US3 needs search hits (US2)
- T031 blocked on T030

### Parallel Opportunities

- T006 ∥ T007 after T005
- T010 ∥ early stubs; T017 ∥ T018; T021 ∥ T020 after T019; T022 ∥ prep; T026 ∥ T025; T033 ∥ T034

### MVP

Complete through **US1** (T004–T015 / AWP **3.1**) for ingest demo; then 3.2 → 3.3 → 3.4.

---

## Implementation Strategy

1. `awp start` / `awp next` on **3.1** — one commit per AWP card
2. Tick Speckit T-ids when the matching AWP card completes
3. Do **not** dual-run `/speckit-implement`
4. Stop before ADR until eval green (clarify lock)

## Notes

- Index root locked: `assistant/data/index/`
- Fusion locked: RRF equal weight v1
- Surface locked: ports + thin CLI
- Covered = all material aspects; else partial + gaps

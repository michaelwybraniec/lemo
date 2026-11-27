# Tasks: Hexagonal Core and MCP (004)

**Input**: Design documents from `specs/004-mcp-hex-core/`  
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
| T004–T008, T010–T012 | **4.1** | done |
| T013–T017 | **4.2** | pending |
| T020–T025 | **4.3** | pending |
| T030–T035 | **4.4** | pending |
| Parent rollup | **4.0** | when children done |

Detailed split:
- **4.1** ← T004–T008, T010–T012 (deps, dirs, move RAG into `lemo/`, ports, app sqlite)
- **4.2** ← T013–T017 (MCP tools health/search/explain + composition + Inspector smoke prep)
- **4.3** ← T020–T025 (catalogue resource, registry validate, CI+health, import lint, docs)
- **4.4** ← T030–T035 (SC, ADR, OQ, RO, handoff)

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Feature define pack + active feature pointer

- [x] T001 Confirm active feature `specs/004-mcp-hex-core` in `assistant/.specify/feature.json`
- [x] T002 Author/refresh `specs/004-mcp-hex-core/plan.md`, `research.md`, `data-model.md`, `quickstart.md`, `contracts/mcp-tools-v0.md` (post-clarify 2026-11-27)
- [x] T003 [P] Ensure AWP Phase 3 tasks cite Speckit `004` and `assistant/base.md` under `assistant/agentic-sdlc/backlog-lemo/pro/tasks/planned/` (re-verify after this tasks refresh)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Confirm 003, create `lemo/` tree, relocate Phase 2, app DB skeleton  
**⚠️ CRITICAL**: MCP tools must not start until hex move + ports exist  
**AWP**: **4.1**

- [x] T004 Confirm Speckit `003` shipped (eval green / ADR-0001 present) before wiring search/explain
- [x] T005 Create `assistant/src/lemo/{domain,application,ports,adapters/{mcp_stdio,chroma,sqlite,fs_framework},cli}/` and `assistant/src/lemo/main.py` per plan
- [x] T006 [US1] Move/wrap Phase 2 modules from `assistant/src/{application,domain,adapters,cli}` into `assistant/src/lemo/` (update imports + pytest paths); remove or shim old paths so no dual tree remains
- [x] T007 [P] [US1] Define ports under `assistant/src/lemo/ports/` matching `contracts/mcp-tools-v0.md` + Phase 2 Ingest/Retrieval/Grounding ports
- [x] T008 [US1] Implement `app_meta` on `assistant/data/lemo-app.sqlite` via `assistant/src/lemo/adapters/sqlite/app_db.py` (framework `ingest_file` stays in `data/index/lemo.sqlite`)

**Checkpoint**: Hex tree hosts RAG; app DB opens; domain still MCP-free

---

## Phase 3: User Story 1 — Hex scaffold complete (P1) 🎯 MVP slice

**Goal**: Composition root wires adapters; domain import lint baseline  
**Independent Test**: `rg` / pytest proves `lemo/domain` has no mcp/chromadb imports; `main.py` constructs app  
**AWP**: **4.1** (finish) / start **4.2**

- [x] T010 [US1] Explicit DI composition in `assistant/src/lemo/main.py` (no heavy DI framework)
- [x] T011 [P] [US1] Add domain-no-MCP (and no chromadb) import test in `assistant/tests/architecture/test_domain_imports.py`
- [x] T012 [P] [US1] Update `assistant/pyproject.toml` package layout / scripts for `lemo` entrypoints

---

## Phase 4: User Story 2 — MCP stdio tools (P1)

**Goal**: `health`, `search_framework`, `explain_topic` over stdio via use cases only  
**Independent Test**: Unit/integration call tools → structured JSON; abstain on OOD; empty index degraded  
**AWP**: **4.2**

- [ ] T013 [US2] Implement Health use case + HealthReport (incl. `catalogue_ok`, cloud disclosure) in `assistant/src/lemo/application/health.py`
- [ ] T014 [US2] Implement MCP tool handlers in `assistant/src/lemo/adapters/mcp_stdio/tools.py` delegating only to application use cases (no direct DB)
- [ ] T015 [US2] Wire `search_framework` → RetrievalPort; `explain_topic` → GroundingPort in mcp_stdio adapter
- [ ] T016 [US2] Expose stdio server entry in `assistant/src/lemo/adapters/mcp_stdio/server.py` (+ console script)
- [ ] T017 [US2] Document MCP Inspector smoke procedure stub in `assistant/docs/mcp-capability-catalogue.md` (fill results in 4.4 / SC-001)

**Checkpoint**: Tools callable via stdio; abstain path covered by tests

---

## Phase 5: User Story 3 — Capability catalogue reality (P1)

**Goal**: Catalogue resource from live registry; CI + health fail on drift  
**Independent Test**: Drift fixture fails test and health `catalogue_match`; catalogue lists only v0 tools  
**AWP**: **4.3**

- [ ] T020 [US3] Implement live tool registry + catalogue generator in `assistant/src/lemo/adapters/mcp_stdio/catalogue.py`
- [ ] T021 [US3] Serve resource `lemo://docs/capability-catalogue` from registry in mcp_stdio
- [ ] T022 [P] [US3] Add pytest asserting catalogue names == registry in `assistant/tests/mcp/test_catalogue_match.py`
- [ ] T023 [US3] Add health check `catalogue_match` (degraded/error on mismatch) in health use case
- [ ] T024 [P] [US3] Add prompt `situation_to_scope` (no invent-framework instructions) in `assistant/src/lemo/adapters/mcp_stdio/prompts.py`
- [ ] T025 [P] [US3] Align human docs under `assistant/docs/` with catalogue (cloud disclosure)

**Checkpoint**: SC-004 enforceable in CI and runtime health

---

## Phase 6: Polish & Cross-Cutting

**Purpose**: SC evidence, ADRs, OQ, handoff  
**AWP**: **4.4**

- [ ] T030 Run MCP Inspector smoke; record client/version/result in `assistant/docs/mcp-capability-catalogue.md` (SC-001)
- [ ] T031 Write `assistant/docs/adr/ADR-0002-hex-package-layout.md` and `assistant/docs/adr/ADR-0003-mcp-tool-v0.md`
- [ ] T032 Update `assistant/specs/OPEN-QUESTIONS.md` for 10.x/11.x/12.x from ship evidence
- [ ] T033 [P] Meet SC-001–SC-005; tick `specs/004-mcp-hex-core/checklists/requirements.md`
- [ ] T034 Confirm `git status -- framework presentation` clean of Phase 3 writes
- [ ] T035 Handoff to Speckit `005` in `specs/SPECS.md`; mark AWP Phase 3 complete; set `feature.json` → `specs/005-catalogue-skills` when 4.0–4.4 done

---

## Dependencies & Execution Order

- Setup → Foundational (move RAG) → US1 composition/lint → US2 MCP tools → US3 catalogue → Polish
- T006 blocks MCP wiring; T020–T023 after tools registered; T030 after server runnable

### Parallel Opportunities

- T007 ∥ T008 after T005; T011 ∥ T012; T022 ∥ T024 ∥ T025; T033 ∥ T034

### MVP

Complete **4.1** (hex move + app DB + import lint) then **4.2** tools for a demoable MCP server.

---

## Implementation Strategy

1. `awp next` on **4.1** — one commit per card
2. Tick Speckit T-ids when the matching AWP card completes
3. Do not dual-run `/speckit-implement`

## Notes

- Clarify locks: `lemo/` move; split DBs; Inspector SC-001; catalogue CI+health

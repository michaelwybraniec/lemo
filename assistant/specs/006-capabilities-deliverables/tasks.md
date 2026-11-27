# Tasks: Capabilities and Deliverables (006)

**Input**: Design documents from `specs/006-capabilities-deliverables/`  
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
| T001–T003 | define | done |
| T004–T008, T010–T014 | **6.1** | done (`8c000d4`) |
| T020–T025 | **6.2** | done (`c78dad5`) |
| T030–T035 | **6.3** | done (`895d3f7`) |
| T040–T047 | **6.4** | done (`436512a`) |
| Parent rollup | **6.0** | done (`0087c79`) |

Detailed split:
- **6.1** ← T004–T008, T010–T014 (deps, dirs, models/ports, curated matrix + GapAnalysis schema)
- **6.2** ← T020–T025 (generate/validate/render GapAnalysis + tests)
- **6.3** ← T030–T035 (MCP tools + registry + export path guard)
- **6.4** ← T040–T047 (INDEX append-only, docs, OQ, SC, ADR-0005, handoff)

Clarify locks (2026-11-27): GapAnalysis E2E only; curated `matrix.json`; `generate_deliverable(type)`; sensitivity field only; INDEX append-only.

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Feature define pack + active feature pointer

- [x] T001 Confirm active feature `specs/006-capabilities-deliverables` in `assistant/.specify/feature.json`
- [x] T002 Author/refresh `specs/006-capabilities-deliverables/plan.md`, `research.md`, `data-model.md`, `quickstart.md`, `contracts/deliverables-jsonschema.md` (post-clarify 2026-11-27)
- [x] T003 [P] Ensure AWP Phase 5 tasks cite Speckit `006` and `assistant/base.md` under `assistant/agentic-sdlc/backlog-lemo/pro/tasks/planned/` (re-verify after this tasks refresh)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Confirm deps; scaffold capabilities/deliverables under `lemo/`; curated matrix + schema skeleton  
**⚠️ CRITICAL**: No invent; matrix curated only; GapAnalysis E2E only; no framework/presentation writes  
**AWP**: **6.1** (start)

- [x] T004 Confirm Speckit `005` catalogue/skills + MCP registry shipped before extending tools
- [x] T005 Create `assistant/src/lemo/{domain/capabilities,domain/deliverables,application/capabilities,application/deliverables,adapters/capabilities_json,adapters/outputs_fs}/` and `assistant/data/capabilities/`, `assistant/outputs/` (gitignore) per plan
- [x] T006 [P] Define `CapabilityDescriptor` / `Deliverable` / `GapAnalysis` body / `ValidationResult` / `OutputsIndexEntry` in `assistant/src/lemo/domain/` per `data-model.md` (`sensitivity` required enum; Assessment/ActionPlan stub-only)
- [x] T007 [P] Define `CapabilityPort` / `DeliverablePort` in `assistant/src/lemo/ports/` per `contracts/deliverables-jsonschema.md`
- [x] T008 Implement curated matrix adapter in `assistant/src/lemo/adapters/capabilities_json/` for `assistant/data/capabilities/matrix.json`

**Checkpoint**: Packages + ports + empty matrix/schema skeleton ready; domain MCP-free

---

## Phase 3: User Story 1 — Enable only framework-supported capabilities (P1) 🎯 MVP slice

**Goal**: Curated matrix load; `capability_list` enabled-only; refuse unsupported  
**Independent Test**: Disabled capability → structured refuse; list ⊆ enabled matrix rows  
**AWP**: **6.1** (matrix) then **6.3** (MCP list)

### Matrix + schema (AWP 6.1)

- [x] T010 [US1] Author curated `assistant/data/capabilities/matrix.json` with evidence refs from `002`/`005` (enable gap_analysis when evidenced; leave assessment/RACI disabled without criteria/roles)
- [x] T011 [US1] Implement matrix load + `list_enabled` / `refuse` use cases in `assistant/src/lemo/application/capabilities/`
- [x] T012 [P] [US1] Publish GapAnalysis JSON Schema at `assistant/schemas/deliverables/gap_analysis.schema.json` (shared Deliverable fields incl. `sensitivity`)
- [x] T013 [P] [US1] Optional stub schemas only (no E2E): `assessment.schema.json` / `action_plan.schema.json` under `assistant/schemas/deliverables/` — must not enable generate
- [x] T014 [P] [US1] Tests: refuse disabled / unknown capability in `assistant/tests/capabilities/test_matrix_refuse.py`

**Checkpoint**: SC-002 demonstrable at service layer

---

## Phase 4: User Story 2 — Generate grounded GapAnalysis deliverables (P1)

**Goal**: GapAnalysisReport generate/validate/render; structural ≠ grounding  
**Independent Test**: generate → schema-valid JSON + MD under `outputs/`; invalid JSON fails validate without write  
**AWP**: **6.2**

- [x] T020 [US2] Implement `generate` for `type=gap_analysis` only in `assistant/src/lemo/application/deliverables/` (reuse retrieval/grounding; other types → `unsupported_type`)
- [x] T021 [US2] Implement `validate_deliverable` (schema via jsonschema + separate grounding check) returning `ValidationResult`
- [x] T022 [US2] Implement Markdown/Mermaid render + `outputs_fs` writer under `assistant/outputs/{type}/{id}.*` (never `framework/` / `presentation/`)
- [x] T023 [P] [US2] Tests: schema round-trip + grounding separation in `assistant/tests/deliverables/test_gap_analysis.py`
- [x] T024 [P] [US2] Tests: export path guard rejects framework roots in `assistant/tests/deliverables/test_export_paths.py`
- [x] T025 [US2] Wire deliverable services in `assistant/src/lemo/main.py`

**Checkpoint**: SC-001/SC-003 demonstrable without MCP

---

## Phase 5: MCP tools + path guard (US1+US2 surface)

**Goal**: Live MCP tools + registry match; capability_list / generate / validate  
**Independent Test**: tools/list includes new tools; unsupported → structured refuse; catalogue_match green  
**AWP**: **6.3**

- [x] T030 [US1] MCP tool `capability_list` in `assistant/src/lemo/adapters/mcp_stdio/`
- [x] T031 [US2] MCP tools `generate_deliverable` + `validate_deliverable` (single generate tool with `type` arg — clarify)
- [x] T032 Extend `TOOL_REGISTRY` / `IMPLEMENTED_TOOLS` + `docs/mcp-capability-catalogue.md` so CI+health `catalogue_match` passes
- [x] T033 [P] Tests: MCP handler invoke refuse/generate paths in `assistant/tests/mcp/test_deliverable_tools.py`
- [x] T034 [P] Extend `tests/mcp/test_stdio_smoke.py` to call `capability_list` / `generate_deliverable` (or validate) when index/matrix present
- [x] T035 Confirm exports never write into `framework/` / `presentation/` (guard + test)

**Checkpoint**: FR-P5-006 tools live; 9.12 no external PM write-back

---

## Phase 6: User Story 3 — Agent discovery of exports (P1)

**Goal**: Append-only INDEX + `lemo://outputs/index`  
**Independent Test**: N exports → N INDEX entries; resource mirrors file  
**AWP**: **6.4** (start)

- [x] T040 [US3] Implement append-only `INDEX.json` update in `assistant/src/lemo/adapters/outputs_fs/` (no auto-prune)
- [x] T041 [US3] MCP resource `lemo://outputs/index` in mcp_stdio
- [x] T042 [P] [US3] Tests: INDEX append retains prior entries in `assistant/tests/deliverables/test_index_append.py`

---

## Phase 7: Polish & Cross-Cutting

**Purpose**: Docs, OQ, SC, ADR, handoff  
**AWP**: **6.4**

- [x] T043 Write `assistant/docs/capability-matrix.md` aligned to curated JSON (+ §8 evidence notes)
- [x] T044 [P] Write `assistant/docs/adr/ADR-0005-initial-deliverable-types.md` (GapAnalysis E2E lock)
- [x] T045 Update `assistant/specs/OPEN-QUESTIONS.md` for 8.x / 9.x from ship evidence
- [x] T046 [P] Meet SC-001–SC-005; tick `specs/006-capabilities-deliverables/checklists/requirements.md`
- [x] T047 Confirm `git status -- framework presentation` clean; handoff to Speckit `007` in `SPECS.md`; mark AWP Phase 5 complete; set `feature.json` → `specs/007-packaging-ops-qa` when 6.0–6.4 done

---

## Dependencies & Execution Order

- Setup → Foundational (6.1) → US1 matrix (6.1) → US2 generate (6.2) → MCP (6.3) → US3 INDEX + polish (6.4)
- T010 blocks T011/T030; T012/T020 block generate; T022 blocks T040; T031/T032 before catalogue_match green

### Parallel Opportunities

- T006 ∥ T007 after T005; T012 ∥ T013; T023 ∥ T024; T033 ∥ T034; T042 ∥ T044 ∥ T046

### MVP

Complete **6.1** + **6.2** (matrix + GapAnalysis E2E files) then **6.3** MCP for demoable generate.

---

## Implementation Strategy

1. `awp next` on **6.1** — one commit per card
2. Tick Speckit T-ids when the matching AWP card completes
3. Do not dual-run `/speckit-implement`

## Notes

- Clarify locks encoded above; Assessment/ActionPlan not E2E
- Package paths under `assistant/src/lemo/` (hex from 004)
- base.md §8 / §9 ownership; FR-025 / 9.12 no external PM

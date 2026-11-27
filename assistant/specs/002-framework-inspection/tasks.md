# Tasks: Framework Inspection (002)

**Input**: Design documents from `specs/002-framework-inspection/`  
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
| T001–T003 | define / Phase 0 | done |
| T004, T005, T006 | **2.1** | **done** |
| T007 | **2.2** | done |
| T008 | **2.3** | done |
| T009 | **2.4** | done |
| T010, T011 | **2.5** | done |
| T012, T013, T014 | **2.6** | done |
| T015, T016, T017, T018 | **2.7** | done (await SC-006) |
| T019 | **2.7** | blocked — human acceptance |
| Parent rollup | **2.0** | when children done |

Detailed AWP split used by backlog:
- **2.2** ← T007 · **2.3** ← T008 · **2.4** ← T009 · **2.5** ← T010–T011 · **2.6** ← T012–T014 · **2.7** ← T015–T019

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Feature define pack + active feature pointer

- [x] T001 Confirm active feature `specs/002-framework-inspection` in `assistant/.specify/feature.json`
- [x] T002 Author `specs/002-framework-inspection/plan.md`, `research.md`, `data-model.md`, `quickstart.md`, `contracts/inspection-report.md`
- [x] T003 [P] Ensure AWP Phase 1 tasks cite Speckit `002` and `assistant/base.md` under `assistant/agentic-sdlc/backlog-lemo/pro/tasks/planned/`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Read-only inventory artifacts (SC-004) — MUST complete before report body work  
**⚠️ CRITICAL**: User story report drafting depends on these files  
**AWP**: **2.1**

- [x] T004 Create `assistant/docs/framework-inventory/tree.txt` and required `assistant/docs/framework-inventory/tree.json` listing README outline + all files under `framework/` (read-only)
- [x] T005 Create `assistant/docs/framework-inventory/manifest-summary.md` from `framework/MANIFEST.json` (kind counts + id/parent table)
- [x] T006 [P] Create `assistant/docs/framework-inventory/relationship-samples.md` by copying `framework-map-relations` from `framework/overview/framework-map.md` (evidence only)

**Checkpoint**: Inventory complete — `tree.json` + `tree.txt` + `manifest-summary.md` + `relationship-samples.md` present; no `framework/` / `presentation/` writes

---

## Phase 3: User Story 1 — Inspect without modifying (P1) 🎯 MVP

**Goal**: Complete `assistant/docs/framework-inspection.md` with structure, explicit/implicit examples, mixed classification, hybrid ID strategy, attestation, handoffs  
**Independent Test**: Report exists; ≥10 paths; ≥3 explicit + ≥3 strict-useful implicit; states mixed; `git` clean for framework/presentation  
**AWP**: **2.2**–**2.6**

### Implementation for User Story 1

- [x] T007 [US1] Draft `assistant/docs/framework-inspection.md` sections 1–2 (scope/method + tree/MANIFEST summary linking `assistant/docs/framework-inventory/`) — AWP **2.2**
- [x] T008 [US1] Add section 3 Explicit relationships in `assistant/docs/framework-inspection.md` with ≥3 concrete path examples and ≥2 mechanisms (`manifest_parent`, `framework_map_relations`, and/or markdown/TOC) — AWP **2.3**
- [x] T009 [P] [US1] Add section 4 Implicit relationships in `assistant/docs/framework-inspection.md` with ≥3 **strict-useful** examples (not MANIFEST parent / map-relations / explicit md-TOC); label inferred/non-official — AWP **2.4**
- [x] T010 [US1] Add section 5 Overall classification **mixed** with rationale citing `assistant/base.md` §21/§19 in `assistant/docs/framework-inspection.md` — AWP **2.5**
- [x] T011 [US1] Add section 6 Catalogue/ID strategy in `assistant/docs/framework-inspection.md`: **recommend hybrid** (MANIFEST id + anchors); alternatives as candidates only unless human-approved deviation — AWP **2.5**
- [x] T012 [US1] Add sections 8–9 (read-only attestation + handoffs to Speckit `003` and `005`) in `assistant/docs/framework-inspection.md` — AWP **2.6**
- [x] T013 [US1] Add section 10 Acceptance gate note (human accept required before `003` / AWP `3.x`) in `assistant/docs/framework-inspection.md` — AWP **2.6**
- [x] T014 [US1] Verify `git status` / diff shows **no** changes under `framework/` or `presentation/` attributable to this work — AWP **2.6**

**Checkpoint**: US1 report body meets SC-001–SC-005 content; RO attestation done

---

## Phase 4: User Story 2 — Factual OQs with observed evidence (P1)

**Goal**: Feed OPEN-QUESTIONS from observations without false §20 closure  
**Independent Test**: `assistant/specs/OPEN-QUESTIONS.md` notes/status updated for observed 3.x/4.x; `base.md` §20 ticked only when fully evidenced  
**AWP**: **2.7** (with polish)

- [x] T015 [US2] Update `assistant/specs/OPEN-QUESTIONS.md` notes/status from inspection observations for 3.x (and 4.x prep notes if evidenced); do **not** mass-close — AWP **2.7**
- [x] T016 [US2] Tick matching rows in `assistant/base.md` §20 **only** when fully evidenced in this checkout; leave others open — AWP **2.7**
- [x] T017 [US2] Ensure report section 7 Deferred open questions in `assistant/docs/framework-inspection.md` lists remaining OQ ids — AWP **2.7**

**Checkpoint**: Tracker honest; no invented framework answers

---

## Phase 5: User Story 3 — Preserve design context + human gate (P1)

**Goal**: No overclaim of later phases; human acceptance before `003`  
**Independent Test**: Report does not claim RAG/MCP/skills/packaging done; SC-006 acceptance recorded before feature.json → `003`  
**AWP**: **2.7**

- [x] T018 [US3] Confirm `assistant/docs/framework-inspection.md` links `assistant/base.md` and does not claim `003`–`007` product work is done; update `specs/002-framework-inspection/checklists/requirements.md` SC boxes when met — AWP **2.7**
- [ ] T019 [US3] Obtain **human acceptance** of `assistant/docs/framework-inspection.md`; record in AWP task Activity (or checklist); only then mark AWP Phase 1 complete and set `assistant/.specify/feature.json` to `specs/003-rag-grounding` — AWP **2.7** (FR-P1-007 / SC-006)

**Checkpoint**: Phase 1 exit + human gate satisfied

---

## Phase 6: Polish & Cross-Cutting

- [ ] T020 [P] Run `assistant/specs/002-framework-inspection/quickstart.md` verify commands
- [ ] T021 [P] Spot-check ≥3 inventory paths exist under `framework/` and MANIFEST kind counts match `assistant/docs/framework-inventory/manifest-summary.md`

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: Done
- **Foundational (Phase 2)**: Done (AWP 2.1) — blocks US1 report body
- **US1 (Phase 3)**: After foundational — MVP report
- **US2 (Phase 4)**: After US1 sections exist (needs observations)
- **US3 (Phase 5)**: After US1 content + US2 tracker updates; **human gate** last
- **Polish**: After US1 minimum; preferably with US2/US3

### User Story Dependencies

- **US1**: No dependency on US2/US3
- **US2**: Needs US1 report evidence
- **US3**: Needs US1 complete enough for acceptance; includes gate before `003`

### Parallel Opportunities

- T008 and T009 can proceed in parallel after T007 skeleton (different report sections)
- T020 and T021 parallel after artifacts exist
- T015–T017 sequential with care (same tracker files)

### Parallel example (after T007)

```text
T008 explicit section  ||  T009 implicit section
```

---

## Implementation Strategy

### MVP (User Story 1)

Complete T007–T014 → shippable inspection report + RO proof. Then `awp next` through cards **2.2**–**2.6**.

### Incremental

1. US1 report → 2. US2 OPEN-QUESTIONS honesty → 3. US3 human accept → advance to `003`

### AWP execution note

Ship via `awp next` using the Speckit ↔ AWP map. Tick Speckit checkboxes when the mapped AWP card completes.

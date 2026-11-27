# Tasks: Framework Inspection (002)

**Input**: `specs/002-framework-inspection/` plan + spec  
**Design reference**: `assistant/base.md`  
**Execution**: Prefer **AWP** (`awp next`) citing these Speckit task IDs — no dual Speckit implement.

## Phase 1: Setup

- [x] T001 Confirm active feature `specs/002-framework-inspection` in `.specify/feature.json`
- [x] T002 Author `plan.md`, `research.md`, `data-model.md`, `quickstart.md`, `contracts/inspection-report.md`
- [x] T003 [P] Ensure AWP Task 2 / Phase 1 tasks cite Speckit feature `002` and `assistant/base.md` (task-2.0.md Notes updated; subtasks may inherit)

## Phase 2: Foundational (read-only inventory)

- [x] T004 Inventory `framework/` paths from README TOC + list all files; write `assistant/docs/framework-inventory/tree.txt` (or `.json`) without modifying `framework/`
- [x] T005 Parse `framework/MANIFEST.json`: count nodes by `kind`, list ids with `parent`; summarize in notes for the report
- [x] T006 [P] Extract `framework-map-relations` block from `framework/overview/framework-map.md` into `assistant/docs/framework-inventory/relationship-samples.md` (copy evidence only)

## Phase 3: User Story — Inspect without modifying (P1)

- [ ] T007 Draft `assistant/docs/framework-inspection.md` sections: scope/method, tree/MANIFEST summary
- [ ] T008 Document **explicit** relationship mechanisms with ≥3 concrete path examples (MANIFEST parent, map relations, markdown links)
- [ ] T009 Document **implicit** relationship evidence with ≥3 concrete path examples
- [ ] T010 State overall **mixed** classification with rationale referencing design §21 / clarification Q1
- [ ] T011 Recommend catalogue/ID strategy (default hybrid MANIFEST id + section anchors; inferred labelled)
- [ ] T012 Add read-only attestation + handoffs to Speckit `003` and `005`
- [ ] T013 Verify `git status` / diff shows **no** changes under `framework/` or `presentation/`

## Phase 4: User Story — Preserve design context (P1)

- [ ] T014 Confirm report links to `assistant/base.md` and does not claim later phases (RAG/MCP/skills productisation) are done
- [ ] T015 [P] Update `specs/002-framework-inspection/checklists/requirements.md` when SC-001–SC-003 met

## Phase 5: Polish / handoff

- [ ] T016 Mark AWP Phase 1 tasks complete when report accepted
- [ ] T017 Set `.specify/feature.json` to `specs/003-rag-grounding` when ready for next Speckit plan

## Parallel

- T004–T006 can run in parallel after T002
- T008 and T009 can run in parallel after T007 skeleton exists

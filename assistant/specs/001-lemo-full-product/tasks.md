# Tasks: Lemo Full Product (Program Orchestration)

**Input**: Design documents from `/specs/001-lemo-full-product/`  
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/  
**Note**: These tasks finish **001 only**. They do **not** implement Lemo application code. Delivery code starts at `002`.

## Format: `[ID] [P?] [Story] Description`

---

## Phase 1: Setup (program artifacts)

- [x] T001 Create program feature directory `specs/001-lemo-full-product/` with design-source link to full `base.md`
- [x] T002 Write program `spec.md` without shortening decided requirements; attach clarifications Q1–Q3
- [x] T003 [P] Create chronology features `002`–`007` + `specs/SPECS.md` + shared `_shared/design-source/base.md`
- [x] T004 [P] Document Speckit-defines / AWP-ships rule in `assistant/README.md`, `SPECS.md`, `base.md` §22.1

---

## Phase 2: Foundational (001 plan pack)

- [x] T005 Run Speckit `setup-plan` and author `plan.md` as program orchestration (no app implementation in 001)
- [x] T006 [P] Write `research.md` (locked decisions + deferred phase research)
- [x] T007 [P] Write `data-model.md` (shared entities; open questions not invented)
- [x] T008 [P] Write `quickstart.md` and `contracts/program-orchestration.md`
- [x] T009 Update program checklist and mark `spec.md` status for completed orchestration plan

---

## Phase 3: User Story — Program context preserved (P1)

- [x] T010 Verify shared `specs/_shared/design-source/base.md` matches `assistant/base.md`
- [x] T011 [P] Ensure each of `002`–`007` links complete `base.md` + verbatim owned `sections-verbatim.md`
- [x] T012 Record in AWP backlog that Speckit `001` is program complete and delivery starts at `002` (backlog + SPECS notes)

---

## Phase 4: User Story — Handoff to Phase 1 delivery (P1)

- [x] T013 Set `.specify/feature.json` active feature to `specs/002-framework-inspection`
- [x] T014 Refine AWP planned tasks to cite Speckit features `002`–`007`
- [x] T015 Speckit plan/tasks for `002`–`007` prepared (prepare-all-specs)
- [x] T016 Execution rule confirmed: `awp next` only — no dual Speckit implement
- [x] T019 [P] Author `docs/product-ux.md` provisional defaults for §1–§2
- [x] T020 [P] Author `specs/OPEN-QUESTIONS.md` living tracker for §20
- [x] T021 Deepen define packs `003`–`007` (research/data-model/contracts/plan/tasks) beyond stubs

---

## Phase 5: Polish (001 closure)

- [x] T017 Confirm constitution gates in `plan.md` still PASS
- [x] T018 Mark handoff complete; freeze further product scope in 001 — ship via AWP from Task 2 / Speckit `002`

## Parallel opportunities

- Done

# Task ID: 2.0
# Title: Phase 1: Framework inspection; explicit vs implicit relationships
# Status: [x] Completed
# Priority: high
# Owner: Dev Team
# Estimated Effort: 6h
# Source: awp refine ALL 2026-11-27 (Speckit + assistant/base.md)

## Description
Parent for Speckit `002-framework-inspection`. Complete when 2.1–2.7 done.
Deliverable: `assistant/docs/framework-inspection.md` (mixed relationships; read-only).

## Dependencies
- [x] Task ID: 1.0 (completed)

## Testing Instructions
SC-001–SC-003; inventory under docs/framework-inventory/

## Security Review
`framework/` and `presentation/` read-only; writes only under `assistant/`.

## Risk Assessment
Scope creep into other phases; inventing framework content — refuse both.

## Acceptance Criteria
- [x] All subtasks 2.1–2.7 complete
- [x] `assistant/docs/framework-inspection.md` accepted (mixed + ≥3 explicit + ≥3 implicit + ID strategy)
- [x] No diffs under framework/ or presentation/

## Definition of Done
- [x] All acceptance criteria above are met
- [x] Testing Instructions verification done
- [x] Changes committed with AWP commit standard referencing task 2.0

## Measurable Outcomes
- **Verification Criteria**: Named artifacts/behaviours in acceptance criteria are demonstrable
- **Observable Outcomes**: Deliverables under `assistant/` only

## Speckit / design references
- Speckit `002-framework-inspection` T004, T005, T006, T007, T008, T009, T010, T011, T012, T013, T014, T015, T016, T017, T018, T019
- Canonical: `assistant/base.md`
- OQ: `assistant/specs/OPEN-QUESTIONS.md`
- Execute via `awp next`; Speckit defines / AWP ships
- T-ids = exact Speckit ship checklist (gaps in numbering are intentional)
- §3 §4 §21 §22 Phase 1
- contracts/inspection-report.md

## Notes
Parent container · Phase 1

## Sub-tasks
- [ ] Task ID: 2.1
- [ ] Task ID: 2.2
- [ ] Task ID: 2.3
- [ ] Task ID: 2.4
- [ ] Task ID: 2.5
- [ ] Task ID: 2.6
- [ ] Task ID: 2.7
## Activity
- 2026-11-27 14:49 — 2026-11-27 — Phase 1 parent closed after 2.1–2.7 and human acceptance
- 2026-11-27 — Phase 1 complete: subtasks 2.1–2.7 done; report accepted; no framework/presentation writes.
- 2026-11-27 — Task created / prior refine
- - 2026-11-27 — awp refine ALL parents 2.0–7.0 vs Speckit deepened packs + base.md

## Completed
[x] Done

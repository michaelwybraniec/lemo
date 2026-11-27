# Task ID: 2.1
# Title: Inventory framework tree + MANIFEST + relationship samples
# Status: [x] Completed
# Priority: high
# Owner: Dev Team
# Estimated Effort: 3h
# Source: awp refine ALL 2026-11-27 (Speckit + assistant/base.md)

## Description
Speckit T004, T005, T006. Write **required** `tree.txt` + `tree.json`, MANIFEST kind/parent summary, and copied framework-map-relations samples under `assistant/docs/framework-inventory/`.

## Dependencies
- [x] Task ID: 1.0 (completed)

## Testing Instructions
Spot-check 3 paths; MANIFEST count matches summary

## Security Review
`framework/` and `presentation/` read-only; writes only under `assistant/`.

## Risk Assessment
Scope creep into other phases; inventing framework content — refuse both.

## Acceptance Criteria
- [x] tree.txt **and** tree.json exist (both required)
- [x] manifest-summary.md with kind counts + parents
- [x] relationship-samples.md evidence-only
- [x] no framework/presentation diffs

## Definition of Done
- [x] All acceptance criteria above are met
- [x] Testing Instructions verification done
- [x] Changes committed with AWP commit standard referencing task 2.1

## Measurable Outcomes
- **Verification Criteria**: Named artifacts/behaviours in acceptance criteria are demonstrable
- **Observable Outcomes**: Deliverables under `assistant/` only

## Speckit / design references
- Speckit `002-framework-inspection` T004, T005, T006
- Canonical: `assistant/base.md`
- OQ: `assistant/specs/OPEN-QUESTIONS.md`
- Execute via `awp next`; Speckit defines / AWP ships

## Notes
Subtask · 002-framework-inspection T004, T005, T006

## Sub-tasks

## Activity
- 2026-11-27 14:28 — awp next — 2.1 inventory complete; start 2.2 report skeleton (Speckit T007)
- 2026-11-27 14:28 — Status reset — task 2.2 started
- 2026-11-27 14:02 — awp start — Phase 1 ship begins (Speckit 002 T004–T006)
- 2026-11-27 — Delivered `docs/framework-inventory/` (tree, MANIFEST summary, relations); commit `c7a05c8`; awaiting `awp next` → complete 2.1 / start 2.2
- 2026-11-27 — Task created / prior refine
- - 2026-11-27 — awp refine ALL parents 2.0–7.0 vs Speckit deepened packs + base.md

## Completed
[ ] Pending

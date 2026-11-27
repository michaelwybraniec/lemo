# Task ID: 6.1
# Title: Scaffold + curated matrix + GapAnalysis schema
# Status: [x] Completed
# Priority: high
# Owner: Dev Team
# Estimated Effort: 4h
# Source: awp refine 2026-11-27 + Speckit tasks refresh post-clarify

## Description
Speckit T004–T008, T010–T014. Confirm 005; scaffold `lemo` capabilities/deliverables packages; curated `matrix.json`; GapAnalysis schema (+ optional stubs); matrix load/refuse tests.

## Dependencies
- [x] Task ID: 5.0 (completed)

## Testing Instructions
Schema validates sample GapAnalysis JSON; disabled capability refused at service layer

## Security Review
`framework/` and `presentation/` read-only; writes only under `assistant/`.

## Risk Assessment
Scope creep into other phases; inventing framework content — refuse both.

## Acceptance Criteria
- [ ] packages + ports + matrix adapter exist
- [ ] curated matrix.json with evidence refs
- [ ] gap_analysis.schema.json published (sensitivity required)
- [ ] refuse tests green for disabled/unknown

## Definition of Done
- [ ] All acceptance criteria above are met
- [ ] Testing Instructions verification done
- [ ] Changes committed with AWP commit standard referencing task 6.1
- [ ] Speckit T004–T008, T010–T014 ticked when done

## Measurable Outcomes
- **Verification Criteria**: Named artifacts/behaviours in acceptance criteria are demonstrable
- **Observable Outcomes**: Deliverables under `assistant/` only

## Speckit / design references
- Speckit `006-capabilities-deliverables` T004, T005, T006, T007, T008, T010, T011, T012, T013, T014
- Canonical: `assistant/base.md`
- Execute via `awp next`; Speckit defines / AWP ships

## Notes
Subtask · US1 foundation · clarify: curated matrix; GapAnalysis schema only E2E

## Sub-tasks

## Activity
- 2026-11-27 17:14 — 6.1 committed 8c000d4; start GapAnalysis generate/validate/render T020–T025
- 2026-11-27 17:14 — Status reset — task 6.2 started
- 2026-11-27 17:12 — awp next Phase 5: start scaffold + curated matrix + GapAnalysis schema T004–T014
- 2026-11-27 — Aligned to Speckit tasks refresh (T004–T014)
- 2026-11-27 — Task created / prior refine

## Completed
[ ] Pending

# Task ID: 6.0
# Title: Phase 5: Application capabilities and deliverables
# Status: [ ] Pending
# Priority: high
# Owner: Dev Team
# Estimated Effort: 12h
# Source: awp refine 2026-11-27 + Speckit tasks refresh post-clarify

## Description
Parent for Speckit `006-capabilities-deliverables`. Complete when 6.1–6.4 done.
Clarify: GapAnalysis E2E only; curated matrix.json; generate_deliverable(type); sensitivity field; INDEX append-only.

## Dependencies
- [x] Task ID: 5.0 (completed)

## Testing Instructions
capability_list enabled-only; generate→validate→render GapAnalysis; INDEX append; refuse unsupported; no framework writes

## Security Review
`framework/` and `presentation/` read-only; writes only under `assistant/`.

## Risk Assessment
Scope creep into other phases; inventing framework content — refuse both.

## Acceptance Criteria
- [ ] Subtasks 6.1–6.4 complete
- [ ] GapAnalysisReport E2E (JSON + schema + MD)
- [ ] unsupported refused; curated matrix SoT
- [ ] INDEX append-only; exports outside framework/

## Definition of Done
- [ ] All acceptance criteria above are met
- [ ] Testing Instructions verification done
- [ ] Changes committed with AWP commit standard referencing task 6.0

## Measurable Outcomes
- **Verification Criteria**: Named artifacts/behaviours in acceptance criteria are demonstrable
- **Observable Outcomes**: Deliverables under `assistant/` only

## Speckit / design references
- Speckit `006-capabilities-deliverables` T004–T008, T010–T014, T020–T025, T030–T035, T040–T047
- Map: **6.1**←T004–T008,T010–T014 · **6.2**←T020–T025 · **6.3**←T030–T035 · **6.4**←T040–T047
- Canonical: `assistant/base.md` §8 §9
- Execute via `awp next`; Speckit defines / AWP ships

## Notes
Parent · Phase 5

## Sub-tasks
- [ ] Task ID: 6.1
- [ ] Task ID: 6.2
- [ ] Task ID: 6.3
- [ ] Task ID: 6.4

## Activity
- 2026-11-27 — Aligned to Speckit tasks refresh (post-clarify plan/tasks)
- 2026-11-27 — Task created / prior refine

## Completed
[ ] Pending

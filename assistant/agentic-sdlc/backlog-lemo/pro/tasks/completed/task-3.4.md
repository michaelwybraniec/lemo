# Task ID: 3.4
# Title: Eval gate + ADR-0001 + OQ + verify/handoff
# Status: [x] Completed
# Priority: high
# Owner: Dev Team
# Estimated Effort: 3h
# Source: awp refine 2026-11-27 + Speckit tasks refresh post-clarify

## Description
Speckit T030–T035. Run minimum eval set green; **then** write ADR-0001; update OPEN-QUESTIONS 5.x/6.x; meet SC-001–SC-005; RO attest; handoff to 004 / advance feature.json.

## Dependencies
- [ ] Task ID: 3.3

## Testing Instructions
`pytest assistant/tests/evaluation/` (minimum contract fixtures) green before ADR

## Security Review
`framework/` and `presentation/` read-only; writes only under `assistant/`.

## Risk Assessment
Scope creep into other phases; inventing framework content — refuse both. Do not lock ADR before eval.

## Acceptance Criteria
- [x] Minimum eval fixtures all pass (incl. covered/partial/abstain/negatives)
- [x] ADR-0001 written only after eval green
- [x] OPEN-QUESTIONS updated for 5.x/6.x from evidence
- [x] SC-001–SC-005 / checklist ship boxes evidenced
- [x] no framework/presentation diffs
- [x] handoff notes for 004; feature.json → 004 only when Phase 2 closed

## Definition of Done
- [x] All acceptance criteria above are met
- [x] Testing Instructions verification done
- [x] Changes committed with AWP commit standard referencing task 3.4
- [x] Speckit T030–T035 ticked when done

## Measurable Outcomes
- **Verification Criteria**: Named artifacts/behaviours in acceptance criteria are demonstrable
- **Observable Outcomes**: Deliverables under `assistant/` only

## Speckit / design references
- Speckit `003-rag-grounding` T030, T031, T032, T033, T034, T035
- Canonical: `assistant/base.md`
- OQ: `assistant/specs/OPEN-QUESTIONS.md`
- Execute via `awp next`; Speckit defines / AWP ships

## Notes
Subtask · polish · clarify: ADR only after eval fixtures pass

## Sub-tasks

## Activity
- 2026-11-27 15:06 — 2026-11-27 — Phase 2 card closed
- 2026-11-27 — awp next: eval green; ADR-0001; OQ/SC; feature.json → 004
- 2026-11-27 15:05 — 2026-11-27 — awp next: 3.3 grounding done; start eval/ADR/OQ T030–T035
- 2026-11-27 — Aligned to Speckit tasks refresh (T030–T035 + ADR gate)
- 2026-11-27 — Task created / prior refine

## Completed
[ ] Pending

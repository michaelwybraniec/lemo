# Task ID: 2.5
# Title: Mixed classification + catalogue/ID strategy
# Status: [x] Completed
# Priority: high
# Owner: Dev Team
# Estimated Effort: 2h
# Source: awp refine ALL 2026-11-27 (Speckit + assistant/base.md)

## Description
Speckit T010, T011. State mixed (Q1); **recommend hybrid** MANIFEST+anchors (alternatives as candidates only unless human-approved); inferred labelled. (OPEN-QUESTIONS / §20 updates → AWP 2.7 / T015–T016.)

## Dependencies
- [ ] Task ID: 2.3
- [ ] Task ID: 2.4

## Testing Instructions
Search report for mixed + inferred

## Security Review
`framework/` and `presentation/` read-only; writes only under `assistant/`.

## Risk Assessment
Scope creep into other phases; inventing framework content — refuse both.

## Acceptance Criteria
- [x] Mixed classification with rationale
- [x] Hybrid ID strategy recommended (non-hybrid only if human-approved)
- [x] inferred labelling rule stated

## Definition of Done
- [x] All acceptance criteria above are met
- [x] Testing Instructions verification done
- [x] Changes committed with AWP commit standard referencing task 2.5

## Measurable Outcomes
- **Verification Criteria**: Named artifacts/behaviours in acceptance criteria are demonstrable
- **Observable Outcomes**: Deliverables under `assistant/` only

## Speckit / design references
- Speckit `002-framework-inspection` T010, T011
- Canonical: `assistant/base.md`
- OQ: `assistant/specs/OPEN-QUESTIONS.md`
- Execute via `awp next`; Speckit defines / AWP ships

## Notes
Subtask · 002-framework-inspection T010, T011

## Sub-tasks

## Activity
- 2026-11-27 14:32 — 2026-11-27 — awp next: T010–T011 closed; start T012–T014 attestation/handoffs
- 2026-11-27 14:32 — Status reset — task 2.6 started
- 2026-11-27 — awp next: verified §5 mixed + §6 hybrid ID (T010–T011)
- 2026-11-27 14:32 — 2026-11-27 — awp next: T009 implicit §4 closed; start T010–T011 mixed + hybrid ID
- 2026-11-27 — Task created / prior refine
- - 2026-11-27 — awp refine ALL parents 2.0–7.0 vs Speckit deepened packs + base.md

## Completed
[x] Done

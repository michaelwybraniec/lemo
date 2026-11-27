# Task ID: 3.3
# Title: Grounding covered/partial/abstain + CLI ground
# Status: [x] Completed
# Priority: high
# Owner: Dev Team
# Estimated Effort: 4h
# Source: awp refine 2026-11-27 + Speckit tasks refresh post-clarify

## Description
Speckit T022–T026. GroundingPort with claim kinds; **covered** only if all material aspects supported else **partial**+`gaps` or **abstain**; always abstain outside framework (incl. general-advice); encode 5.1–5.4; CLI `ground`; fixtures gnd-*.

## Dependencies
- [ ] Task ID: 3.2

## Testing Instructions
Known full-aspect → covered; incomplete → partial+gaps; invented maturity / general-advice → abstain; no invented requirements

## Security Review
`framework/` and `presentation/` read-only; writes only under `assistant/`.

## Risk Assessment
Scope creep into other phases; inventing framework content — refuse both.

## Acceptance Criteria
- [x] covered/partial/abstain statuses work per clarify rule
- [x] `gaps` populated on partial
- [x] outside-framework + general-advice → abstain
- [x] synthesis vs requirement/recommendation labelled
- [x] citations on framework claims
- [x] CLI ground runnable
- [x] gnd-* fixtures/tests present

## Definition of Done
- [x] All acceptance criteria above are met
- [x] Testing Instructions verification done
- [x] Changes committed with AWP commit standard referencing task 3.3
- [x] Speckit T022–T026 ticked when done

## Measurable Outcomes
- **Verification Criteria**: Named artifacts/behaviours in acceptance criteria are demonstrable
- **Observable Outcomes**: Deliverables under `assistant/` only

## Speckit / design references
- Speckit `003-rag-grounding` T022, T023, T024, T025, T026
- Canonical: `assistant/base.md`
- OQ: `assistant/specs/OPEN-QUESTIONS.md`
- Execute via `awp next`; Speckit defines / AWP ships

## Notes
Subtask · US3 · clarify: covered = all material aspects

## Sub-tasks

## Activity
- 2026-11-27 15:05 — 2026-11-27 — awp next: 3.3 grounding done; start eval/ADR/OQ T030–T035
- 2026-11-27 15:05 — Status reset — task 3.4 started
- 2026-11-27 — awp next: grounding covered/partial/abstain fixtures green
- 2026-11-27 15:05 — 2026-11-27 — awp next: 3.2 RRF done; start grounding T022–T026
- 2026-11-27 — Aligned to Speckit tasks refresh (T022–T026 + covered/partial)
- 2026-11-27 — Task created / prior refine

## Completed
[ ] Pending

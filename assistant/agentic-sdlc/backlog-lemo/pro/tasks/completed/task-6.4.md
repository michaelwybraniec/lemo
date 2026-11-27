# Task ID: 6.4
# Title: INDEX append-only + docs + OQ + handoff
# Status: [x] Completed
# Priority: high
# Owner: Dev Team
# Estimated Effort: 3h
# Source: awp refine 2026-11-27 + Speckit tasks refresh post-clarify

## Description
Speckit T040–T047. Append-only INDEX + `lemo://outputs/index`; capability-matrix.md; ADR-0005; OPEN-QUESTIONS 8.x/9.x; SC checklist; RO attest; handoff to `007`.

## Dependencies
- [x] Task ID: 6.3

## Testing Instructions
N exports → N INDEX entries; checklist SC boxes; pytest green

## Security Review
`framework/` and `presentation/` read-only; writes only under `assistant/`.

## Risk Assessment
Scope creep into other phases; inventing framework content — refuse both.

## Acceptance Criteria
- [x] INDEX append-only + outputs resource
- [x] capability-matrix.md + curated JSON aligned
- [x] ADR-0005 + OPEN-QUESTIONS 8.x/9.x
- [x] SC-001–SC-005 evidenced
- [x] handoff to 007; feature.json advance when Phase 5 closed

## Definition of Done
- [x] All acceptance criteria above are met
- [x] Testing Instructions verification done
- [ ] Changes committed with AWP commit standard referencing task 6.4
- [x] Speckit T040–T047 ticked when done

## Measurable Outcomes
- **Verification Criteria**: Named artifacts/behaviours in acceptance criteria are demonstrable
- **Observable Outcomes**: Deliverables under `assistant/` only

## Speckit / design references
- Speckit `006-capabilities-deliverables` T040, T041, T042, T043, T044, T045, T046, T047
- Canonical: `assistant/base.md`
- Execute via `awp next`; Speckit defines / AWP ships

## Notes
Subtask · US3 + polish · clarify: INDEX append-only; ADR-0005

## Sub-tasks

## Activity
- 2026-11-27 17:18 — 2026-11-27 — 6.4 committed 436512a; close Phase 5 parent 6.0
- 2026-11-27 17:18 — Status reset — task 6.0 started
- 2026-11-27 18:25 — INDEX/docs/ADR-0005/OQ/handoff ready; Speckit T040–T047 ticked
- 2026-11-27 17:17 — 6.3 committed 895d3f7; start INDEX + docs + OQ + handoff T040–T047
- 2026-11-27 — Aligned to Speckit tasks refresh (T040–T047)
- 2026-11-27 — Task created / prior refine

## Completed
[ ] Pending

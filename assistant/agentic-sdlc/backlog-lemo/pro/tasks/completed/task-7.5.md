# Task ID: 7.5
# Title: OPEN-QUESTIONS + SC verify + Phase 6 close
# Status: [x] Completed
# Priority: high
# Owner: Dev Team
# Estimated Effort: 2h
# Source: awp refine 2026-11-27 + Speckit tasks refresh post-clarify

## Description
Speckit T050–T056. Update OPEN-QUESTIONS 13–18; tick base.md §20 only with evidence; SC checklist; RO attest; optional ADR; SPECS/BASE-COVERAGE/`feature.json` close; mark parent 7.0 complete.

## Dependencies
- [x] Task ID: 7.4

## Testing Instructions
Diff §20 carefully; checklist SC boxes; git status framework/presentation clean

## Security Review
`framework/` and `presentation/` read-only; writes only under `assistant/`.

## Risk Assessment
Scope creep into other phases; inventing framework content — refuse both.

## Acceptance Criteria
- [x] OPEN-QUESTIONS 13–18 updated from evidence
- [x] §20 ticks only where evidence exists
- [x] SC-001–SC-005 met
- [x] no framework/presentation diffs
- [x] Phase 6 / 7.0 closable

## Definition of Done
- [x] All acceptance criteria above are met
- [x] Testing Instructions verification done
- [x] Changes committed with AWP commit standard referencing task 7.5
- [x] Speckit T050–T056 ticked when done

## Measurable Outcomes
- **Verification Criteria**: Named artifacts/behaviours in acceptance criteria are demonstrable
- **Observable Outcomes**: Deliverables under `assistant/` only

## Speckit / design references
- Speckit `007-packaging-ops-qa` T050, T051, T052, T053, T054, T055, T056
- Canonical: `assistant/base.md`
- Execute via `awp next`; Speckit defines / AWP ships

## Notes
Subtask · polish · handoff close program packaging track

## Sub-tasks

## Activity
- 2026-11-27 17:37 — 2026-11-27 — 7.5 committed d4ddd53 (OQ SC ADR-0006); start parent Phase 6 close
- 2026-11-27 17:37 — Status reset — task 7.0 started
- 2026-11-27 17:37 — OQ 13–18, §20, SC checklist, ADR-0006, SPECS/BASE-COVERAGE/feature.json; T050–T056 evidence
- 2026-11-27 17:36 — 2026-11-27 — 7.4 committed e1430bc; start OQ SC Phase 6 close T050–T056
- 2026-11-27 — Aligned to Speckit tasks refresh (T050–T056)
- 2026-11-27 — Task created / prior refine

## Completed
[ ] Pending

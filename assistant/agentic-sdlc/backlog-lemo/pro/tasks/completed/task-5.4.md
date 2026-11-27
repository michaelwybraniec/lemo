# Task ID: 5.4
# Title: Skills docs §4.4 + OQ + verify/handoff
# Status: [x] Completed
# Priority: high
# Owner: Dev Team
# Estimated Effort: 2h
# Source: awp refine 2026-11-27 + Speckit tasks refresh post-clarify

## Description
Speckit T040–T046. `docs/skills-catalogue.md` + §4.4 v1; MCP docs align; OPEN-QUESTIONS 4.x/7.x; SC checklist; RO attest; ADR if needed; handoff to `006`.

## Dependencies
- [ ] Task ID: 5.3

## Testing Instructions
Docs exist; checklist SC boxes evidenced; pytest green

## Security Review
`framework/` and `presentation/` read-only; writes only under `assistant/`.

## Risk Assessment
Scope creep into other phases; inventing framework content — refuse both.

## Acceptance Criteria
- [x] skills-catalogue.md published with §4.4 v1
- [x] OPEN-QUESTIONS 4.x/7.x updated
- [x] SC-001–SC-005 evidenced
- [x] no framework/presentation diffs
- [x] handoff to 006; feature.json advance when Phase 4 closed

## Definition of Done
- [x] All acceptance criteria above are met
- [x] Testing Instructions verification done
- [ ] Changes committed with AWP commit standard referencing task 5.4
- [x] Speckit T040–T046 ticked when done

## Measurable Outcomes
- **Verification Criteria**: Named artifacts/behaviours in acceptance criteria are demonstrable
- **Observable Outcomes**: Deliverables under `assistant/` only

## Speckit / design references
- Speckit `005-catalogue-skills` T040, T041, T042, T043, T044, T045, T046
- Canonical: `assistant/base.md`
- Execute via `awp next`; Speckit defines / AWP ships

## Notes
Subtask · US3 + polish

## Sub-tasks

## Activity
- 2026-11-27 16:50 — 5.4 committed 72141ab; start Phase 4 parent rollup 5.0
- 2026-11-27 16:50 — Status reset — task 5.0 started
- 2026-11-27 17:55 — Docs §4.4 + ADR-0004 + OQ/SC/handoff to 006; feature.json → 006
- 2026-11-27 16:47 — 5.3 committed 12736f9; start docs §4.4 + OQ + handoff T040–T046
- 2026-11-27 — Aligned to Speckit tasks refresh (T040–T046)
- 2026-11-27 — Task created / prior refine

## Completed
[ ] Pending

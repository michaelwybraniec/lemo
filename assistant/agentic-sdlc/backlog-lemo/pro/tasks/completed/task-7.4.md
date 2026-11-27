# Task ID: 7.4
# Title: Eval pytest ship gate + catalogue + OS matrix + 15.6
# Status: [x] Completed
# Priority: high
# Owner: Dev Team
# Estimated Effort: 4h
# Source: awp refine 2026-11-27 + Speckit tasks refresh post-clarify

## Description
Speckit T040–T045. Expand seeded eval (retrieval/grounding/abstain/deliverable/security) as **pytest ship gate**; align MCP catalogue; OS smoke matrix; document 15.6 + cloud disclosure; security/eval docs.

## Dependencies
- [ ] Task ID: 7.3

## Testing Instructions
pytest evaluation green; docs grep 15.6/cloud; catalogue_match; OS matrix present (no invented versions)

## Security Review
`framework/` and `presentation/` read-only; writes only under `assistant/`.

## Risk Assessment
Scope creep into other phases; inventing framework content — refuse both.

## Acceptance Criteria
- [ ] eval covers retrieval/grounding/abstain/deliverable/security (pytest gate)
- [ ] capability catalogue matches live server
- [ ] OS matrix recorded from smoke notes
- [ ] 15.6 + cloud disclosure documented
- [ ] human inferred-edge review not required for ship

## Definition of Done
- [ ] All acceptance criteria above are met
- [ ] Testing Instructions verification done
- [ ] Changes committed with AWP commit standard referencing task 7.4
- [ ] Speckit T040–T045 ticked when done

## Measurable Outcomes
- **Verification Criteria**: Named artifacts/behaviours in acceptance criteria are demonstrable
- **Observable Outcomes**: Deliverables under `assistant/` only

## Speckit / design references
- Speckit `007-packaging-ops-qa` T040, T041, T042, T043, T044, T045
- Canonical: `assistant/base.md`
- Execute via `awp next`; Speckit defines / AWP ships

## Notes
Subtask · US3 · clarify: pytest eval gate

## Sub-tasks

## Activity
- 2026-11-27 17:36 — 2026-11-27 — 7.4 committed e1430bc; start OQ SC Phase 6 close T050–T056
- 2026-11-27 17:36 — Status reset — task 7.5 started
- 2026-11-27 17:35 — 2026-11-27 — 7.3 committed abea917; start eval suite + docs T040–T045
- 2026-11-27 — Aligned to Speckit tasks refresh (T040–T045)
- 2026-11-27 — Task created / prior refine

## Completed
[ ] Pending

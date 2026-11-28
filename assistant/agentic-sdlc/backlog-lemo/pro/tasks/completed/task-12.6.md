# Task ID: 12.6
# Title: US6 — Client invoke handoff for 011 US3
# Status: [x] Completed
# Priority: medium
# Owner: Dev Team
# Estimated Effort: 2h
# Source: Speckit 012 T075–T081 · AWP 12.6

## Description
Write handoff-011-skill-invoke.md (field→allow/refuse + Compatibility if 011 ships early); link SPECS, 011 tasks US3, skills-catalogue, contract; doc test; quickstart US6.

## Dependencies
- [ ] Task ID: 12.5

## Testing Instructions
pytest tests/docs/test_skills_portable_docs_012.py -k handoff; link check

## Security Review
No `framework/` or `presentation/` writes; skills remain non-MCP primitives (no `run_skill` / `invoke_skill`); evidence-only curated skills only.

## Risk Assessment
Skipping contract fields or inventing skills breaks portable Spec→Skill→Tools promise and Client `011` US3 handoff.

## Acceptance Criteria
- [ ] handoff doc with refuse table matching contract
- [ ] SPECS + 011 tasks.md + skills-catalogue + contract cross-links
- [ ] Compatibility section for pre-012 Client invoke
- [ ] Doc test green
- [ ] No Client UI implemented in 012

## Definition of Done
- [ ] All acceptance criteria met
- [ ] Speckit T-ids for this card ticked in `specs/012-skills-portable-contract/tasks.md`
- [ ] Committed with task id 12.6 (commitStandard)
- [ ] Kanban → Completed via backlog_sync

## Speckit / design references
- `assistant/specs/012-skills-portable-contract/` (spec · plan · tasks · contracts · quickstart)
- `assistant/docs/skills-catalogue.md` · ADR-0008 (when present)

## Activity
- 2026-11-28 22:16 — 12.6 done 7bea67f; start 12.7 polish SPECS regressions close 012
- 2026-11-28 22:16 — Status reset — task 12.7 started
- 2026-11-28 22:15 — 12.5 done 0bfb19a; start 12.6 Client invoke handoff
- 2026-11-28 — Task created for Phase 11 / Speckit 012 (skills portable contract)

## Completed
[ ] Pending

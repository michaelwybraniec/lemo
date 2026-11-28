# Task ID: 12.7
# Title: Polish — SPECS, regressions, BASE-COVERAGE, close 012
# Status: [x] Completed
# Priority: medium
# Owner: Dev Team
# Estimated Effort: 2h
# Source: Speckit 012 T082–T090 · AWP 12.7

## Description
Confirm SPECS/spec status; pytest skills+mcp and evaluation+security; mcp-capability-catalogue final sync; walk quickstart; BASE-COVERAGE notes; confirm no framework/presentation diffs; mark AWP map done.

## Dependencies
- [ ] Task ID: 12.6

## Testing Instructions
pytest tests/skills tests/mcp tests/evaluation tests/security -q; git status framework/ presentation/

## Security Review
No `framework/` or `presentation/` writes; skills remain non-MCP primitives (no `run_skill` / `invoke_skill`); evidence-only curated skills only.

## Risk Assessment
Skipping contract fields or inventing skills breaks portable Spec→Skill→Tools promise and Client `011` US3 handoff.

## Acceptance Criteria
- [ ] SPECS.md 012 ship notes + Active now accurate
- [ ] Regressions green (SC-008)
- [ ] quickstart E2E checklist recorded
- [ ] No framework/ or presentation/ modifications
- [ ] tasks.md AWP map statuses updated

## Definition of Done
- [ ] All acceptance criteria met
- [ ] Speckit T-ids for this card ticked in `specs/012-skills-portable-contract/tasks.md`
- [ ] Committed with task id 12.7 (commitStandard)
- [ ] Kanban → Completed via backlog_sync

## Speckit / design references
- `assistant/specs/012-skills-portable-contract/` (spec · plan · tasks · contracts · quickstart)
- `assistant/docs/skills-catalogue.md` · ADR-0008 (when present)

## Activity
- 2026-11-28 22:16 — 12.7 done 4c2b6fb — Speckit 012 / AWP Phase 11 shipped
- 2026-11-28 22:16 — 12.6 done 7bea67f; start 12.7 polish SPECS regressions close 012
- 2026-11-28 — Task created for Phase 11 / Speckit 012 (skills portable contract)

## Completed
[ ] Pending

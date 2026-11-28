# Task ID: 12.1
# Title: US1 — Three-mode Spec→Skill→Tools contract docs
# Status: [x] Completed
# Priority: high
# Owner: Dev Team
# Estimated Effort: 2h
# Source: Speckit 012 T011–T017 · AWP 12.1

## Description
Expand skills-catalogue.md with Spec→Skill→Tools and three modes (MCP / no-tools / symbiosis); complete ADR-0008 Accepted (D1–D8 incl. MCP Builder); cross-link mcp-capability-catalogue; SC-001 checklist + doc test; OQ 7.6 status in OPEN-QUESTIONS (no base.md rewrite).

## Dependencies
- [ ] Task ID: 12.0

## Testing Instructions
pytest tests/docs/test_skills_portable_docs_012.py; SC-001 reader checklist

## Security Review
No `framework/` or `presentation/` writes; skills remain non-MCP primitives (no `run_skill` / `invoke_skill`); evidence-only curated skills only.

## Risk Assessment
Skipping contract fields or inventing skills breaks portable Spec→Skill→Tools promise and Client `011` US3 handoff.

## Acceptance Criteria
- [ ] skills-catalogue.md states three modes + Spec→Skill→Tools + offline first-class + skills ≠ MCP tools + symbiosis
- [ ] ADR-0008 Accepted with research decisions
- [ ] mcp-capability-catalogue cross-link; no run_skill
- [ ] SC-001 doc test green
- [ ] OQ 7.6 tracker note
- [ ] quickstart US1 updated

## Definition of Done
- [ ] All acceptance criteria met
- [ ] Speckit T-ids for this card ticked in `specs/012-skills-portable-contract/tasks.md`
- [ ] Committed with task id 12.1 (commitStandard)
- [ ] Kanban → Completed via backlog_sync

## Speckit / design references
- `assistant/specs/012-skills-portable-contract/` (spec · plan · tasks · contracts · quickstart)
- `assistant/docs/skills-catalogue.md` · ADR-0008 (when present)

## Activity
- 2026-11-28 22:11 — 12.1 done 1159408; start 12.2 SkillEntry contract fields + validate
- 2026-11-28 22:11 — Status reset — task 12.2 started
- 2026-11-28 22:11 — awp auto 12.1-12.7: start 12.1 US1 three-mode contract docs
- 2026-11-28 — Task created for Phase 11 / Speckit 012 (skills portable contract)

## Completed
[ ] Pending

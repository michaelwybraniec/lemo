# Task ID: 12.0
# Title: Foundation — tool allowlist, ADR stub, no run_skill guard
# Status: [x] Completed
# Priority: high
# Owner: Dev Team
# Estimated Effort: 2h
# Source: Speckit 012 T004–T010 · AWP 12.0

## Description
Create `tool_allowlist.py` with live MCP tool ids; unit tests; ADR-0008 stub (Proposed); MCP registry test excluding run_skill/invoke_skill; quickstart Prerequisites; constitution note (assistant-only paths). Confirm SkillsService + skills.json remain SoT.

## Dependencies
- [x] Speckit 012 define (specify+plan+tasks)
- [x] Speckit 005/006 shipped

## Testing Instructions
pytest tests/skills/test_tool_allowlist.py tests/mcp/test_no_run_skill.py (or registry sibling) from assistant/

## Security Review
No `framework/` or `presentation/` writes; skills remain non-MCP primitives (no `run_skill` / `invoke_skill`); evidence-only curated skills only.

## Risk Assessment
Skipping contract fields or inventing skills breaks portable Spec→Skill→Tools promise and Client `011` US3 handoff.

## Acceptance Criteria
- [x] ALLOWED_TOOL_IDS + assert_tools_allowed in application/skills/tool_allowlist.py
- [x] test_tool_allowlist.py accept/reject
- [x] ADR-0008 stub + constitution note
- [x] Registry guard: no run_skill / invoke_skill
- [x] quickstart Prerequisites updated
- [x] No framework/ writes

## Definition of Done
- [ ] All acceptance criteria met
- [ ] Speckit T-ids for this card ticked in `specs/012-skills-portable-contract/tasks.md`
- [ ] Committed with task id 12.0 (commitStandard)
- [ ] Kanban → Completed via backlog_sync

## Speckit / design references
- `assistant/specs/012-skills-portable-contract/` (spec · plan · tasks · contracts · quickstart)
- `assistant/docs/skills-catalogue.md` · ADR-0008 (when present)

## Activity
- 2026-11-28 21:57 — 12.0 done c94a421 — allowlist, ADR-0008 stub, no run_skill tests; next 12.1
- 2026-11-28 21:56 — awp next: start 12.0 foundation — tool allowlist, ADR stub, no run_skill
- 2026-11-28 — Task created for Phase 11 / Speckit 012 (skills portable contract)

## Completed
[ ] Pending

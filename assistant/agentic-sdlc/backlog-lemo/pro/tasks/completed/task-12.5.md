# Task ID: 12.5
# Title: US5 — Trajectory + MCP Builder–style read-only evals
# Status: [x] Completed
# Priority: medium
# Owner: Dev Team
# Estimated Effort: 3h
# Source: Speckit 012 T061–T074 · AWP 12.5

## Description
Trajectory fixtures (ids, tool policy, optional top order, fabricate negatives); ≥5 MCP read-only Q/A; trajectory helper; wire into ship gate + evaluation README; fixtures for mcp-builder-lemo + codebase current-state; no framework mutation.

## Dependencies
- [ ] Task ID: 12.4

## Testing Instructions
pytest tests/evaluation/test_skills_trajectory_012.py test_mcp_readonly_012.py tests/evaluation/test_ship_gate.py -q

## Security Review
No `framework/` or `presentation/` writes; skills remain non-MCP primitives (no `run_skill` / `invoke_skill`); evidence-only curated skills only.

## Risk Assessment
Skipping contract fields or inventing skills breaks portable Spec→Skill→Tools promise and Client `011` US3 handoff.

## Acceptance Criteria
- [ ] Positive trajectory + fabricate negative fixtures green
- [ ] ≥5 MCP read-only Qs match; framework readonly asserted
- [ ] evaluation README lists new suite kinds
- [ ] Ship-gate includes trajectory / mcp_readonly
- [ ] quickstart US5 updated

## Definition of Done
- [ ] All acceptance criteria met
- [ ] Speckit T-ids for this card ticked in `specs/012-skills-portable-contract/tasks.md`
- [ ] Committed with task id 12.5 (commitStandard)
- [ ] Kanban → Completed via backlog_sync

## Speckit / design references
- `assistant/specs/012-skills-portable-contract/` (spec · plan · tasks · contracts · quickstart)
- `assistant/docs/skills-catalogue.md` · ADR-0008 (when present)

## Activity
- 2026-11-28 22:15 — 12.5 done 0bfb19a; start 12.6 Client invoke handoff
- 2026-11-28 22:15 — Status reset — task 12.6 started
- 2026-11-28 22:14 — 12.4 done; start 12.5 trajectory + MCP read-only evals
- 2026-11-28 — Task created for Phase 11 / Speckit 012 (skills portable contract)

## Completed
[ ] Pending

# Task ID: 12.3
# Title: US3 — Domain ship-set upgrade + spine skills
# Status: [x] Completed
# Priority: high
# Owner: Dev Team
# Estimated Effort: 4h
# Source: Speckit 012 T033–T048 · AWP 12.3

## Description
DOMAIN_SHIP_SET_IDS (7); upgrade four existing skills to full contract; add skill-user-spec-write, skill-gap-analysis-compose, skill-mcp-builder-lemo; all required_tools []; offline walk note; docs table + ship_set tests.

## Dependencies
- [ ] Task ID: 12.2

## Testing Instructions
pytest tests/skills/test_ship_set.py -q; offline checklist for one skill

## Security Review
No `framework/` or `presentation/` writes; skills remain non-MCP primitives (no `run_skill` / `invoke_skill`); evidence-only curated skills only.

## Risk Assessment
Skipping contract fields or inventing skills breaks portable Spec→Skill→Tools promise and Client `011` US3 handoff.

## Acceptance Criteria
- [ ] Seven ship-set skills in skills.json pass validate + validate_ship_set
- [ ] All required_tools == []
- [ ] MCP-Builder-Lemo has four phases; no invent doctrine
- [ ] skills-catalogue + quickstart US3 updated
- [ ] ship_set.py ids match JSON

## Definition of Done
- [ ] All acceptance criteria met
- [ ] Speckit T-ids for this card ticked in `specs/012-skills-portable-contract/tasks.md`
- [ ] Committed with task id 12.3 (commitStandard)
- [ ] Kanban → Completed via backlog_sync

## Speckit / design references
- `assistant/specs/012-skills-portable-contract/` (spec · plan · tasks · contracts · quickstart)
- `assistant/docs/skills-catalogue.md` · ADR-0008 (when present)

## Activity
- 2026-11-28 22:13 — 12.3 done; start 12.4 Anthropic SKILL dual packaging
- 2026-11-28 22:13 — Status reset — task 12.4 started
- 2026-11-28 22:12 — 12.2 done 229189f; start 12.3 Domain ship-set skills
- 2026-11-28 — Task created for Phase 11 / Speckit 012 (skills portable contract)

## Completed
[ ] Pending

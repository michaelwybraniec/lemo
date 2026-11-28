# Task ID: 12.2
# Title: US2 — SkillEntry contract fields + validate + discover prompt
# Status: [x] Completed
# Priority: high
# Owner: Dev Team
# Estimated Effort: 4h
# Source: Speckit 012 T018–T032 · AWP 12.2

## Description
Extend SkillEntry (slice, tool policy, success outcome/trajectory, recovery, export_path); validate + allowlist + required∩forbidden; validate_ship_set separate from load validate; discover/MCP payload passes fields; update DISCOVER_SKILLS_FOR_SITUATION prompt; tests for offline-valid, invent-id, bad tools, ship incompleteness.

## Dependencies
- [ ] Task ID: 12.1

## Testing Instructions
pytest tests/skills/test_validate.py test_discover.py test_ship_set.py tests/mcp/test_tools.py -q

## Security Review
No `framework/` or `presentation/` writes; skills remain non-MCP primitives (no `run_skill` / `invoke_skill`); evidence-only curated skills only.

## Risk Assessment
Skipping contract fields or inventing skills breaks portable Spec→Skill→Tools promise and Client `011` US3 handoff.

## Acceptance Criteria
- [ ] SkillEntry fields + from_dict/to_dict per data-model.md
- [ ] validate enforces allowlist + invalid_skill_tools; empty required_tools OK
- [ ] validate_ship_set requires steps + slice + success + recovery
- [ ] discover ⊆ curated; serializes new fields; never invents ids
- [ ] MCP prompt updated for steps / optional tools / offline
- [ ] skills-catalogue field table + quickstart US2

## Definition of Done
- [ ] All acceptance criteria met
- [ ] Speckit T-ids for this card ticked in `specs/012-skills-portable-contract/tasks.md`
- [ ] Committed with task id 12.2 (commitStandard)
- [ ] Kanban → Completed via backlog_sync

## Speckit / design references
- `assistant/specs/012-skills-portable-contract/` (spec · plan · tasks · contracts · quickstart)
- `assistant/docs/skills-catalogue.md` · ADR-0008 (when present)

## Activity
- 2026-11-28 22:12 — 12.2 done 229189f; start 12.3 Domain ship-set skills
- 2026-11-28 22:12 — Status reset — task 12.3 started
- 2026-11-28 22:11 — 12.1 done 1159408; start 12.2 SkillEntry contract fields + validate
- 2026-11-28 — Task created for Phase 11 / Speckit 012 (skills portable contract)

## Completed
[ ] Pending

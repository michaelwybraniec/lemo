# Task ID: 12.4
# Title: US4 — Anthropic SKILL.md dual packaging + drift check
# Status: [x] Completed
# Priority: high
# Owner: Dev Team
# Estimated Effort: 3h
# Source: Speckit 012 T049–T060 · AWP 12.4

## Description
Implement export.py (export_skill, export_ship_set, check_drift); render SKILL.md + reference/{tool-policy,framework-refs,run-modes}.md under data/catalogue/skills/<id>/; CLI/module entry; commit exports; export_path on entries; ADR regenerate policy; docs dual packaging.

## Dependencies
- [ ] Task ID: 12.3

## Testing Instructions
pytest tests/skills/test_export.py -q; open one SKILL.md offline

## Security Review
No `framework/` or `presentation/` writes; skills remain non-MCP primitives (no `run_skill` / `invoke_skill`); evidence-only curated skills only.

## Risk Assessment
Skipping contract fields or inventing skills breaks portable Spec→Skill→Tools promise and Client `011` US3 handoff.

## Acceptance Criteria
- [ ] Export folders for all DOMAIN_SHIP_SET_IDS
- [ ] Drift check fails on purpose mismatch
- [ ] reference docs include tool policy + three run modes
- [ ] Exports committed or regenerate policy in ADR-0008
- [ ] quickstart US4 documents exact command

## Definition of Done
- [ ] All acceptance criteria met
- [ ] Speckit T-ids for this card ticked in `specs/012-skills-portable-contract/tasks.md`
- [ ] Committed with task id 12.4 (commitStandard)
- [ ] Kanban → Completed via backlog_sync

## Speckit / design references
- `assistant/specs/012-skills-portable-contract/` (spec · plan · tasks · contracts · quickstart)
- `assistant/docs/skills-catalogue.md` · ADR-0008 (when present)

## Activity
- 2026-11-28 22:14 — 12.4 done; start 12.5 trajectory + MCP read-only evals
- 2026-11-28 22:14 — Status reset — task 12.5 started
- 2026-11-28 22:13 — 12.3 done; start 12.4 Anthropic SKILL dual packaging
- 2026-11-28 — Task created for Phase 11 / Speckit 012 (skills portable contract)

## Completed
[ ] Pending

# Task ID: 6.3
# Title: MCP generate/validate/capability_list + registry
# Status: [x] Completed
# Priority: high
# Owner: Dev Team
# Estimated Effort: 3h
# Source: awp refine 2026-11-27 + Speckit tasks refresh post-clarify

## Description
Speckit T030–T035. MCP `capability_list`, `generate_deliverable`, `validate_deliverable`; extend TOOL_REGISTRY / catalogue_match; export path guard; stdio/handler tests. Enforce 9.12 (no external PM) and durable outputs (10.7).

## Dependencies
- [x] Task ID: 6.2

## Testing Instructions
tools/list includes new tools; refuse unknown; catalogue_match green; smoke calls capability_list

## Security Review
`framework/` and `presentation/` read-only; writes only under `assistant/`.

## Risk Assessment
Scope creep into other phases; inventing framework content — refuse both.

## Acceptance Criteria
- [x] three MCP tools wired (single generate with type arg)
- [x] unsupported → structured refuse
- [x] registry ≡ IMPLEMENTED_TOOLS
- [x] exports only under assistant/outputs (or configured non-framework dir)

## Definition of Done
- [x] All acceptance criteria above are met
- [x] Testing Instructions verification done
- [ ] Changes committed with AWP commit standard referencing task 6.3
- [x] Speckit T030–T035 ticked when done

## Measurable Outcomes
- **Verification Criteria**: Named artifacts/behaviours in acceptance criteria are demonstrable
- **Observable Outcomes**: Deliverables under `assistant/` only

## Speckit / design references
- Speckit `006-capabilities-deliverables` T030, T031, T032, T033, T034, T035
- Canonical: `assistant/base.md`
- Execute via `awp next`; Speckit defines / AWP ships

## Notes
Subtask · US1+US2 MCP · clarify: generate_deliverable(type)

## Sub-tasks

## Activity
- 2026-11-27 17:17 — 2026-11-27 — 6.3 committed 895d3f7; start INDEX + docs + OQ + handoff T040–T047
- 2026-11-27 17:17 — Status reset — task 6.4 started
- 2026-11-27 18:15 — MCP tools + registry + tests green; Speckit T030–T035 ticked
- 2026-11-27 17:15 — 6.2 committed c78dad5; start MCP generate/validate/capability_list T030–T035
- 2026-11-27 — Aligned to Speckit tasks refresh (T030–T035)
- 2026-11-27 — Task created / prior refine

## Completed
[ ] Pending

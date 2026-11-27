# Task ID: 4.2
# Title: MCP stdio tools health/search/explain
# Status: [x] Completed
# Priority: high
# Owner: Dev Team
# Estimated Effort: 5h
# Source: awp refine 2026-11-27 + Speckit tasks refresh post-clarify

## Description
Speckit T013–T017. HealthReport use case; MCP tools delegate to use cases only; stdio server; Inspector smoke procedure stub in docs.

## Dependencies
- [ ] Task ID: 4.1

## Testing Instructions
Tool unit tests return structured JSON; explain abstains OOD; empty index degraded

## Security Review
`framework/` and `presentation/` read-only; writes only under `assistant/`.

## Risk Assessment
Scope creep into other phases; inventing framework content — refuse both.

## Acceptance Criteria
- [x] `health` / `search_framework` / `explain_topic` implemented
- [x] Handlers call use cases only (no direct DB)
- [x] Cloud disclosure on health
- [x] Stdio server entrypoint exists
- [x] Inspector smoke doc stub present

## Definition of Done
- [x] All acceptance criteria above are met
- [x] Testing Instructions verification done
- [x] Changes committed with AWP commit standard referencing task 4.2
- [x] Speckit T013–T017 ticked when done

## Measurable Outcomes
- **Verification Criteria**: Named artifacts/behaviours in acceptance criteria are demonstrable
- **Observable Outcomes**: Deliverables under `assistant/` only

## Speckit / design references
- Speckit `004-mcp-hex-core` T013, T014, T015, T016, T017
- Canonical: `assistant/base.md`
- Execute via `awp next`; Speckit defines / AWP ships

## Notes
Subtask · US2 · SC-001 Inspector required at 4.4

## Sub-tasks

## Activity
- 2026-11-27 15:48 — 2026-11-27 — awp next: 4.2 MCP tools shipped; start catalogue registry CI+health T020–T025
- 2026-11-27 15:48 — Status reset — task 4.3 started
- 2026-11-27 — Implemented health/search/explain MCP stdio; T013–T017; Inspector stub
- 2026-11-27 15:44 — 2026-11-27 — awp next: 4.1 done; start MCP stdio tools T013–T017
- 2026-11-27 — Aligned to Speckit tasks refresh (T013–T017)
- 2026-11-27 — Task created / prior refine

## Completed
[x] Done 2026-11-27 — MCP tools + Inspector stub; pytest 16 passed

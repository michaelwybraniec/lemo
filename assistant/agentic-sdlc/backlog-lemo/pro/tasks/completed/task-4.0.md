# Task ID: 4.0
# Title: Phase 3: Hexagonal core and MCP stdio
# Status: [x] Completed
# Priority: high
# Owner: Dev Team
# Estimated Effort: 14h
# Source: awp refine 2026-11-27 + Speckit tasks refresh post-clarify

## Description
Parent for Speckit `004-mcp-hex-core`. Complete when 4.1–4.4 done.
Clarify: `lemo/` hex + move Phase 2 RAG; split index vs `lemo-app.sqlite`; catalogue registry CI+health; Inspector SC-001.

## Dependencies
- [x] Task ID: 3.0 (completed)

## Testing Instructions
Domain import lint; tool unit tests; catalogue match; Inspector smoke documented

## Security Review
`framework/` and `presentation/` read-only; writes only under `assistant/`.

## Risk Assessment
Scope creep into other phases; inventing framework content — refuse both.

## Acceptance Criteria
- [x] Subtasks 4.1–4.4 complete
- [x] MCP health/search/explain demonstrable
- [x] Catalogue matches live tools (CI + health)
- [x] no framework/presentation diffs

## Definition of Done
- [x] All acceptance criteria above are met
- [x] Testing Instructions verification done
- [x] Changes committed with AWP commit standard referencing task 4.0

## Measurable Outcomes
- **Verification Criteria**: Named artifacts/behaviours in acceptance criteria are demonstrable
- **Observable Outcomes**: Deliverables under `assistant/` only

## Speckit / design references
- Speckit `004-mcp-hex-core` T004–T008, T010–T017, T020–T025, T030–T035
- Map: **4.1**←T004–T008,T010–T012 · **4.2**←T013–T017 · **4.3**←T020–T025 · **4.4**←T030–T035
- Canonical: `assistant/base.md`
- Execute via `awp next`; Speckit defines / AWP ships

## Notes
Parent · Phase 3

## Sub-tasks
- [x] Task ID: 4.1
- [x] Task ID: 4.2
- [x] Task ID: 4.3
- [x] Task ID: 4.4

## Activity
- 2026-11-27 15:53 — 2026-11-27 — Phase 3 parent complete; children 4.1–4.4 shipped
- 2026-11-27 — Phase 3 parent complete after 4.1–4.4
- 2026-11-27 — Aligned to Speckit tasks refresh (post-clarify plan/tasks)
- 2026-11-27 — Task created / prior refine

## Completed
[x] Done 2026-11-27 — Hex + MCP Phase 3 closed

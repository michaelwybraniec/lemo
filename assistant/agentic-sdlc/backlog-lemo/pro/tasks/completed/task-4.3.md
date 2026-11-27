# Task ID: 4.3
# Title: Capability catalogue registry + CI/health match
# Status: [x] Completed
# Priority: high
# Owner: Dev Team
# Estimated Effort: 3h
# Source: awp refine 2026-11-27 + Speckit tasks refresh post-clarify

## Description
Speckit T020–T025. Catalogue from live tool registry; resource URI; pytest match; health `catalogue_match`; prompt; docs alignment.

## Dependencies
- [ ] Task ID: 4.2

## Testing Instructions
Drift fixture fails CI test and health check; catalogue lists only implemented tools

## Security Review
`framework/` and `presentation/` read-only; writes only under `assistant/`.

## Risk Assessment
Scope creep into other phases; inventing framework content — refuse both.

## Acceptance Criteria
- [x] Catalogue generated from registry
- [x] Resource `lemo://docs/capability-catalogue` served
- [x] CI test fails on drift
- [x] Health `catalogue_match` degraded/error on drift
- [x] Docs + cloud disclosure aligned

## Definition of Done
- [x] All acceptance criteria above are met
- [x] Testing Instructions verification done
- [x] Changes committed with AWP commit standard referencing task 4.3
- [x] Speckit T020–T025 ticked when done

## Measurable Outcomes
- **Verification Criteria**: Named artifacts/behaviours in acceptance criteria are demonstrable
- **Observable Outcomes**: Deliverables under `assistant/` only

## Speckit / design references
- Speckit `004-mcp-hex-core` T020, T021, T022, T023, T024, T025
- Canonical: `assistant/base.md`
- Execute via `awp next`; Speckit defines / AWP ships

## Notes
Subtask · US3 · clarify: CI + health

## Sub-tasks

## Activity
- 2026-11-27 15:50 — 2026-11-27 — awp next: 4.3 catalogue done; start Inspector/ADR/handoff T030–T035
- 2026-11-27 15:50 — Status reset — task 4.4 started
- 2026-11-27 — Implemented catalogue registry, resource, prompt, drift tests T020–T025
- 2026-11-27 15:48 — 2026-11-27 — awp next: 4.2 MCP tools shipped; start catalogue registry CI+health T020–T025
- 2026-11-27 — Aligned to Speckit tasks refresh (T020–T025)
- 2026-11-27 — Task created / prior refine

## Completed
[x] Done 2026-11-27 — catalogue registry + CI/health; pytest 23 passed

# Task ID: 4.4
# Title: Inspector smoke + ADR + OQ + verify/handoff
# Status: [x] Completed
# Priority: high
# Owner: Dev Team
# Estimated Effort: 3h
# Source: awp refine 2026-11-27 + Speckit tasks refresh post-clarify

## Description
Speckit T030–T035. MCP Inspector smoke (SC-001); ADR-0002/0003; OPEN-QUESTIONS 10–12; SC checklist; RO attest; handoff to 005.

## Dependencies
- [ ] Task ID: 4.3

## Testing Instructions
Inspector smoke recorded; checklist SC boxes evidenced; pytest green

## Security Review
`framework/` and `presentation/` read-only; writes only under `assistant/`.

## Risk Assessment
Scope creep into other phases; inventing framework content — refuse both.

## Acceptance Criteria
- [x] Inspector smoke documented (Desktop optional)
- [x] ADR-0002 and ADR-0003 written
- [x] OPEN-QUESTIONS updated for 10.x/11.x/12.x
- [x] SC-001–SC-005 evidenced
- [x] no framework/presentation diffs
- [x] handoff to 005; feature.json advance only when Phase 3 closed

## Definition of Done
- [x] All acceptance criteria above are met
- [x] Testing Instructions verification done
- [x] Changes committed with AWP commit standard referencing task 4.4
- [x] Speckit T030–T035 ticked when done

## Measurable Outcomes
- **Verification Criteria**: Named artifacts/behaviours in acceptance criteria are demonstrable
- **Observable Outcomes**: Deliverables under `assistant/` only

## Speckit / design references
- Speckit `004-mcp-hex-core` T030, T031, T032, T033, T034, T035
- Canonical: `assistant/base.md`
- Execute via `awp next`; Speckit defines / AWP ships

## Notes
Subtask · polish

## Sub-tasks

## Activity
- 2026-11-27 15:52 — 2026-11-27 — awp next: 4.4 done; Phase 3 polish + 005 handoff
- 2026-11-27 — SC-001 stdio smoke; ADR-0002/0003; OQ 10–12; handoff 005
- 2026-11-27 15:50 — 2026-11-27 — awp next: 4.3 catalogue done; start Inspector/ADR/handoff T030–T035
- 2026-11-27 — Aligned to Speckit tasks refresh (T030–T035)
- 2026-11-27 — Task created / prior refine

## Completed
[x] Done 2026-11-27 — Phase 3 polish + handoff to 005

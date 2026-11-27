# Task ID: 6.2
# Title: GapAnalysis generate + validate + render
# Status: [x] Completed
# Priority: high
# Owner: Dev Team
# Estimated Effort: 4h
# Source: awp refine 2026-11-27 + Speckit tasks refresh post-clarify

## Description
Speckit T020–T025. Implement GapAnalysis-only generate/validate/render; structural vs grounding; outputs_fs path guard; wire `main.py`; unit tests.

## Dependencies
- [ ] Task ID: 6.1

## Testing Instructions
Round-trip generate→validate→render; other types refuse; path guard blocks framework roots

## Security Review
`framework/` and `presentation/` read-only; writes only under `assistant/`.

## Risk Assessment
Scope creep into other phases; inventing framework content — refuse both.

## Acceptance Criteria
- [ ] generate produces canonical GapAnalysis JSON with sources/provenance
- [ ] validate catches schema errors; grounding reported separately
- [ ] MD/Mermaid under assistant/outputs/ only
- [ ] unsupported_type for non-gap_analysis

## Definition of Done
- [ ] All acceptance criteria above are met
- [ ] Testing Instructions verification done
- [ ] Changes committed with AWP commit standard referencing task 6.2
- [ ] Speckit T020–T025 ticked when done

## Measurable Outcomes
- **Verification Criteria**: Named artifacts/behaviours in acceptance criteria are demonstrable
- **Observable Outcomes**: Deliverables under `assistant/` only

## Speckit / design references
- Speckit `006-capabilities-deliverables` T020, T021, T022, T023, T024, T025
- Canonical: `assistant/base.md`
- Execute via `awp next`; Speckit defines / AWP ships

## Notes
Subtask · US2 · clarify: GapAnalysis E2E only

## Sub-tasks

## Activity
- 2026-11-27 17:15 — 6.2 committed c78dad5; start MCP generate/validate/capability_list T030–T035
- 2026-11-27 17:15 — Status reset — task 6.3 started
- 2026-11-27 17:14 — 6.1 committed 8c000d4; start GapAnalysis generate/validate/render T020–T025
- 2026-11-27 — Aligned to Speckit tasks refresh (T020–T025)
- 2026-11-27 — Task created / prior refine

## Completed
[ ] Pending

# Task ID: 1.5
# Title: Delivery guardrails (§22) encoded
# Status: [x] Completed
# Priority: high
# Owner: Dev Team
# Estimated Effort: 1h
# Source: refined from Speckit + assistant/base.md (2026-11-27)

## Description
Encode Speckit defines / AWP ships, no dual-execute, prepare-all-specs then ship, always-abstain / mixed / non-Docker clarifications.

## Dependencies
- [x] Task ID: 1.1
- [x] Task ID: 1.4

## Testing Instructions
Verify acceptance criteria; confirm no unintended writes under `framework/` or `presentation/` unless the task explicitly forbids and checks that.

## Security Review
Read-only toward framework by default; keep secrets out of logs; stay under `assistant/`.

## Risk Assessment
Incomplete grounding or scope creep into later phases — stay within this phase's Speckit feature.

## Acceptance Criteria
- [x] Guardrails visible in README + constitution + backlog notes
- [x] Clarifications Q1 mixed / Q2 always abstain / Q3 first-class non-Docker recorded
- [x] No POC/MVP dual-track left in design

## Definition of Done
- [x] All acceptance criteria above are met
- [x] Basic testing completed
- [x] Changes committed with AWP commit standard referencing task 1.5

## Speckit / design references
- `assistant/base.md` §22
- Clarifications

## Notes
Phase 0 · base.md §22 + Clarifications

## Sub-tasks

## Activity
- 2026-11-27 — Marked complete: prepare-all + deepen + OQ/UX docs present
- 2026-11-27 10:47 — Task created (user.md)
- 2026-11-27 — Refined against Speckit + `assistant/base.md` (awp refine / prepare-all-specs)

## Completed
[x] Completed — Phase 0 define/tooling verified 2026-11-27

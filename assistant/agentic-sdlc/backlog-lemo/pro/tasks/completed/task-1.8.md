# Task ID: 1.8
# Title: Phase 0 close — ready to refine ship tasks / start at 002
# Status: [x] Completed
# Priority: high
# Owner: Dev Team
# Estimated Effort: 1h
# Source: refined from Speckit + assistant/base.md (2026-11-27)

## Description
Confirm Phase 0 define/tooling done; first shipable work is AWP Task 2 / Speckit `002`.

## Dependencies
- [x] Task ID: 1.6
- [x] Task ID: 1.7

## Testing Instructions
Verify acceptance criteria; confirm no unintended writes under `framework/` or `presentation/` unless the task explicitly forbids and checks that.

## Security Review
Read-only toward framework by default; keep secrets out of logs; stay under `assistant/`.

## Risk Assessment
Incomplete grounding or scope creep into later phases — stay within this phase's Speckit feature.

## Acceptance Criteria
- [x] BASE-COVERAGE shows no orphan decided sections
- [x] Human can run awp refine on ship tasks then awp start/next at 2.1
- [x] Phase 0 acceptance documented

## Definition of Done
- [x] All acceptance criteria above are met
- [x] Basic testing completed
- [x] Changes committed with AWP commit standard referencing task 1.8

## Speckit / design references
- SPECS.md
- BASE-COVERAGE.md

## Notes
Phase 0 closure

## Sub-tasks

## Activity
- 2026-11-27 — Marked complete: prepare-all + deepen + OQ/UX docs present
- 2026-11-27 10:47 — Task created (user.md)
- 2026-11-27 — Refined against Speckit + `assistant/base.md` (awp refine / prepare-all-specs)

## Completed
[x] Completed — Phase 0 define/tooling verified 2026-11-27

# Task ID: 1.7
# Title: Link AWP parents 2.0–7.0 to Speckit features
# Status: [x] Completed
# Priority: high
# Owner: Dev Team
# Estimated Effort: 1h
# Source: refined from Speckit + assistant/base.md (2026-11-27)

## Description
Each AWP phase parent cites matching Speckit feature path, base.md sections, and awp-next execution rule.

## Dependencies
- [x] Task ID: 1.3
- [x] Task ID: 1.6

## Testing Instructions
Verify acceptance criteria; confirm no unintended writes under `framework/` or `presentation/` unless the task explicitly forbids and checks that.

## Security Review
Read-only toward framework by default; keep secrets out of logs; stay under `assistant/`.

## Risk Assessment
Incomplete grounding or scope creep into later phases — stay within this phase's Speckit feature.

## Acceptance Criteria
- [x] task-2.0 … task-7.0 contain Speckit / design references
- [x] Speckit T003 link tasks marked done where applicable
- [x] Phase mapping Task N → Speckit 00N documented in backlog

## Definition of Done
- [x] All acceptance criteria above are met
- [x] Basic testing completed
- [x] Changes committed with AWP commit standard referencing task 1.7

## Speckit / design references
- AWP task-2.0.md … task-7.0.md

## Notes
Cross-link refine

## Sub-tasks

## Activity
- 2026-11-27 — Marked complete: prepare-all + deepen + OQ/UX docs present
- 2026-11-27 10:47 — Task created (user.md)
- 2026-11-27 — Refined against Speckit + `assistant/base.md` (awp refine / prepare-all-specs)

## Completed
[x] Completed — Phase 0 define/tooling verified 2026-11-27

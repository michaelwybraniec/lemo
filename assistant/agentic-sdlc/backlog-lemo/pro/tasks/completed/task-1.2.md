# Task ID: 1.2
# Title: Speckit init under assistant/ + constitution
# Status: [x] Completed
# Priority: high
# Owner: Dev Team
# Estimated Effort: 2h
# Source: refined from Speckit + assistant/base.md (2026-11-27)

## Description
Ensure Speckit is initialized under `assistant/` with constitution reflecting Lemo boundaries and Speckit-defines / AWP-ships rule.

## Dependencies
- [x] Task ID: 1.1

## Testing Instructions
Verify acceptance criteria; confirm no unintended writes under `framework/` or `presentation/` unless the task explicitly forbids and checks that.

## Security Review
Read-only toward framework by default; keep secrets out of logs; stay under `assistant/`.

## Risk Assessment
Incomplete grounding or scope creep into later phases — stay within this phase's Speckit feature.

## Acceptance Criteria
- [x] `.specify/` exists under assistant/
- [x] Constitution documents assistant-only writes + Speckit/AWP split
- [x] Program feature `001-lemo-full-product` exists

## Definition of Done
- [x] All acceptance criteria above are met
- [x] Basic testing completed
- [x] Changes committed with AWP commit standard referencing task 1.2

## Speckit / design references
- `assistant/specs/001-lemo-full-product/`
- constitution

## Notes
Phase 0 tooling

## Sub-tasks

## Activity
- 2026-11-27 — Marked complete: prepare-all + deepen + OQ/UX docs present
- 2026-11-27 10:47 — Task created (user.md)
- 2026-11-27 — Refined against Speckit + `assistant/base.md` (awp refine / prepare-all-specs)

## Completed
[x] Completed — Phase 0 define/tooling verified 2026-11-27

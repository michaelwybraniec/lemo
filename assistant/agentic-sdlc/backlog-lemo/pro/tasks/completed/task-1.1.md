# Task ID: 1.1
# Title: Confirm assistant/ boundaries and design source
# Status: [x] Completed
# Priority: high
# Owner: Dev Team
# Estimated Effort: 1h
# Source: refined from Speckit + assistant/base.md (2026-11-27)

## Description
Confirm Lemo work stays under `assistant/`; `framework/` and `presentation/` are read-only. Canonical design is `assistant/base.md` (synced to Speckit `_shared/design-source`).

## Dependencies
- None

## Testing Instructions
Verify acceptance criteria; confirm no unintended writes under `framework/` or `presentation/` unless the task explicitly forbids and checks that.

## Security Review
Read-only toward framework by default; keep secrets out of logs; stay under `assistant/`.

## Risk Assessment
Incomplete grounding or scope creep into later phases — stay within this phase's Speckit feature.

## Acceptance Criteria
- [x] `assistant/base.md` present and cited from AWP + Speckit
- [x] README/SPECS state framework/presentation are out of write scope
- [x] No plan requires editing framework/ or presentation/

## Definition of Done
- [x] All acceptance criteria above are met
- [x] Basic testing completed
- [x] Changes committed with AWP commit standard referencing task 1.1

## Speckit / design references
- `assistant/base.md` §22
- `assistant/specs/SPECS.md`

## Notes
Phase 0 · Speckit program 001 / §22 boundaries

## Sub-tasks

## Activity
- 2026-11-27 — Marked complete: prepare-all + deepen + OQ/UX docs present
- 2026-11-27 10:47 — Task created (user.md)
- 2026-11-27 — Refined against Speckit + `assistant/base.md` (awp refine / prepare-all-specs)

## Completed
[x] Completed — Phase 0 define/tooling verified 2026-11-27

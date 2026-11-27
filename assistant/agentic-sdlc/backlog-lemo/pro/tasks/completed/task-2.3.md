# Task ID: 2.3
# Title: Document explicit relationships (≥3 examples)
# Status: [x] Completed
# Priority: high
# Owner: Dev Team
# Estimated Effort: 2h
# Source: awp refine ALL 2026-11-27 (Speckit + assistant/base.md)

## Description
Speckit T008. Explicit mechanisms: MANIFEST parent, map relations, markdown/TOC links — ≥3 concrete paths.

## Dependencies
- [x] Task ID: 2.2

## Testing Instructions
Each example path exists

## Security Review
`framework/` and `presentation/` read-only; writes only under `assistant/`.

## Risk Assessment
Scope creep into other phases; inventing framework content — refuse both.

## Acceptance Criteria
- [x] Explicit section complete
- [x] ≥3 concrete examples across ≥2 mechanisms
- [x] paths real

## Definition of Done
- [x] All acceptance criteria above are met
- [x] Testing Instructions verification done
- [x] Changes committed with AWP commit standard referencing task 2.3

## Measurable Outcomes
- **Verification Criteria**: Named artifacts/behaviours in acceptance criteria are demonstrable
- **Observable Outcomes**: Deliverables under `assistant/` only

## Speckit / design references
- Speckit `002-framework-inspection` T008
- Canonical: `assistant/base.md`
- OQ: `assistant/specs/OPEN-QUESTIONS.md`
- Execute via `awp next`; Speckit defines / AWP ships

## Notes
Parallel with 2.4 after 2.2

## Sub-tasks

## Activity
- 2026-11-27 14:31 — 2026-11-27 — awp next: T008 explicit §3 done; start T009 implicit §4
- 2026-11-27 14:31 — Status reset — task 2.4 started
- 2026-11-27 14:30 — awp next through Phase 1 — start T008 explicit relationships
- 2026-11-27 — Task created / prior refine
- - 2026-11-27 — awp refine ALL parents 2.0–7.0 vs Speckit deepened packs + base.md

## Completed
[x] Done

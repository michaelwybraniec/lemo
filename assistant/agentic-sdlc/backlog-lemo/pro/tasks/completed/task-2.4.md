# Task ID: 2.4
# Title: Document implicit relationships (≥3 examples)
# Status: [x] Completed
# Priority: high
# Owner: Dev Team
# Estimated Effort: 2h
# Source: awp refine ALL 2026-11-27 (Speckit + assistant/base.md)

## Description
Speckit T009. ≥3 **strict-useful** implicit examples (not MANIFEST parent / map-relations / explicit md-TOC); labelled inferred/non-official.

## Dependencies
- [ ] Task ID: 2.2

## Testing Instructions
Reviewer can distinguish implicit vs explicit

## Security Review
`framework/` and `presentation/` read-only; writes only under `assistant/`.

## Risk Assessment
Scope creep into other phases; inventing framework content — refuse both.

## Acceptance Criteria
- [x] Implicit section complete with ≥3 examples
- [x] inferred vs explicit distinguished
- [x] no invented official edges

## Definition of Done
- [x] All acceptance criteria above are met
- [x] Testing Instructions verification done
- [x] Changes committed with AWP commit standard referencing task 2.4

## Measurable Outcomes
- **Verification Criteria**: Named artifacts/behaviours in acceptance criteria are demonstrable
- **Observable Outcomes**: Deliverables under `assistant/` only

## Speckit / design references
- Speckit `002-framework-inspection` T009
- Canonical: `assistant/base.md`
- OQ: `assistant/specs/OPEN-QUESTIONS.md`
- Execute via `awp next`; Speckit defines / AWP ships

## Notes
Parallel with 2.3 after 2.2

## Sub-tasks

## Activity
- 2026-11-27 — awp next: T009 closed
- 2026-11-27 14:32 — 2026-11-27 — awp next: T009 implicit §4 closed; start T010–T011 mixed + hybrid ID
- 2026-11-27 14:32 — Status reset — task 2.5 started
- 2026-11-27 — awp next: verified §4 Implicit (I1–I3 strict-useful) in framework-inspection.md (T009)
- 2026-11-27 14:31 — 2026-11-27 — awp next: T008 explicit §3 done; start T009 implicit §4
- 2026-11-27 — Task created / prior refine
- - 2026-11-27 — awp refine ALL parents 2.0–7.0 vs Speckit deepened packs + base.md

## Completed
[x] Done

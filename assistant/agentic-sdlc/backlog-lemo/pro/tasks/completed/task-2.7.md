# Task ID: 2.7
# Title: Preserve design context + checklist + phase close
# Status: [x] Completed
# Priority: high
# Owner: Dev Team
# Estimated Effort: 2h
# Source: awp refine ALL 2026-11-27 (Speckit + assistant/base.md)

## Description
Speckit T015–T019: OPEN-QUESTIONS notes; §20 ticks only when fully evidenced; deferred OQs in report; checklist SC; **human acceptance (SC-006)** before advancing `feature.json` to 003.

## Dependencies
- [ ] Task ID: 2.6

## Testing Instructions
Checklist matches report; feature.json check

## Security Review
`framework/` and `presentation/` read-only; writes only under `assistant/`.

## Risk Assessment
Scope creep into other phases; inventing framework content — refuse both.

## Acceptance Criteria
- [x] OPEN-QUESTIONS notes updated (no mass-close)
- [x] Report links base.md; deferred OQs listed
- [x] Checklist updated when SC met
- [x] Human acceptance of report recorded (SC-006)
- [x] feature.json → 003 only after that acceptance

## Definition of Done
- [x] All acceptance criteria above are met
- [x] Testing Instructions verification done
- [x] Changes committed with AWP commit standard referencing task 2.7

## Measurable Outcomes
- **Verification Criteria**: Named artifacts/behaviours in acceptance criteria are demonstrable
- **Observable Outcomes**: Deliverables under `assistant/` only

## Speckit / design references
- Speckit `002-framework-inspection` T015, T016, T017, T018, T019
- Canonical: `assistant/base.md`
- OQ: `assistant/specs/OPEN-QUESTIONS.md`
- Execute via `awp next`; Speckit defines / AWP ships

## Notes
Subtask · 002-framework-inspection T015, T016, T017, T018, T019

## Sub-tasks

## Activity
- 2026-11-27 14:49 — 2026-11-27 — SC-006 accepted; Phase 1 card closed
- 2026-11-27 — human accepted framework-inspection.md (SC-006/T019). feature.json → specs/003-rag-grounding. T020/T021 verify OK.
- 2026-11-27 14:33 — 2026-11-27 — awaiting human acceptance of framework-inspection.md (SC-006 / T019) before Phase 1 close
- 2026-11-27 — awp next: T015–T018 done (OQ notes, §20 evidence ticks, deferred OQs, checklist SC-001–005). **Blocked on T019 / SC-006 human acceptance** — do not advance feature.json to 003.
- 2026-11-27 14:32 — 2026-11-27 — awp next: T012–T014 closed; start T015–T019 design-context + acceptance gate
- 2026-11-27 — Task created / prior refine
- - 2026-11-27 — awp refine ALL parents 2.0–7.0 vs Speckit deepened packs + base.md

## Completed
[x] Done

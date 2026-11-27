# Task ID: 3.0
# Title: Phase 2: Ingest, hybrid RAG, grounding and abstention
# Status: [x] Completed
# Priority: high
# Owner: Dev Team
# Estimated Effort: 12h
# Source: awp refine 2026-11-27 + Speckit tasks refresh post-clarify

## Description
Parent for Speckit `003-rag-grounding`. Complete when 3.1–3.4 done.
Clarify locks: RRF fusion; index `assistant/data/index/`; ports+CLI; covered=all material aspects; ADR-0001 only after eval fixtures pass.

## Dependencies
- [x] Task ID: 2.0 (completed — inspection accepted 2026-11-27)

## Testing Instructions
Run ingest smoke + minimum eval fixture set (contract table) green

## Security Review
`framework/` and `presentation/` read-only; writes only under `assistant/`.

## Risk Assessment
Scope creep into other phases; inventing framework content — refuse both.

## Acceptance Criteria
- [x] Subtasks 3.1–3.4 complete
- [x] Ingest + RRF retrieval + grounding/abstain demonstrable via CLI
- [x] Eval fixtures include covered/partial/abstain + negatives
- [x] ADR-0001 only after eval green
- [x] no framework/presentation diffs

## Definition of Done
- [x] All acceptance criteria above are met
- [x] Testing Instructions verification done
- [x] Changes committed with AWP commit standard referencing task 3.0

## Measurable Outcomes
- **Verification Criteria**: Named artifacts/behaviours in acceptance criteria are demonstrable
- **Observable Outcomes**: Deliverables under `assistant/` only

## Speckit / design references
- Speckit `003-rag-grounding` T004–T007, T010–T026, T030–T035
- Map: **3.1**←T004–T007,T010–T015 · **3.2**←T016–T021 · **3.3**←T022–T026 · **3.4**←T030–T035
- Canonical: `assistant/base.md`
- OQ: `assistant/specs/OPEN-QUESTIONS.md`
- Execute via `awp next`; Speckit defines / AWP ships
- §5 §6 · contracts/retrieval-and-grounding.md · clarify 2026-11-27

## Notes
Parent · Phase 2

## Sub-tasks
- [ ] Task ID: 3.1
- [ ] Task ID: 3.2
- [ ] Task ID: 3.3
- [ ] Task ID: 3.4

## Activity
- 2026-11-27 15:06 — 2026-11-27 — Phase 2 parent closed after 3.1–3.4
- 2026-11-27 — Phase 2 parent closed after 3.1–3.4
- 2026-11-27 — Aligned to Speckit tasks refresh (post-clarify plan/tasks)
- 2026-11-27 — Task created / prior refine

## Completed
[ ] Pending

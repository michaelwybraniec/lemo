# Task ID: 3.2
# Title: Hybrid RRF retrieval + CLI search
# Status: [x] Completed
# Priority: high
# Owner: Dev Team
# Estimated Effort: 4h
# Source: awp refine 2026-11-27 + Speckit tasks refresh post-clarify

## Description
Speckit T016–T021. Vector (provisional MiniLM) + FTS5 keyword; fuse via **RRF equal weight**; metadata filters; thin CLI `search`; fixture `ret-known-practice`.

## Dependencies
- [ ] Task ID: 3.1

## Testing Instructions
Query known practice → expected path family; filters exclude outsiders; empty index → no fabricated passages

## Security Review
`framework/` and `presentation/` read-only; writes only under `assistant/`.

## Risk Assessment
Scope creep into other phases; inventing framework content — refuse both.

## Acceptance Criteria
- [x] `search` returns `RetrievalHit` list with provenance
- [x] `score_fused` is RRF (equal weight v1)
- [x] vector and FTS5 channels both contribute
- [x] filters (`path_prefix`, etc.) work
- [x] CLI search runnable
- [x] `ret-known-practice` fixture/test present

## Definition of Done
- [x] All acceptance criteria above are met
- [x] Testing Instructions verification done
- [x] Changes committed with AWP commit standard referencing task 3.2
- [x] Speckit T016–T021 ticked when done

## Measurable Outcomes
- **Verification Criteria**: Named artifacts/behaviours in acceptance criteria are demonstrable
- **Observable Outcomes**: Deliverables under `assistant/` only

## Speckit / design references
- Speckit `003-rag-grounding` T016, T017, T018, T019, T020, T021
- Canonical: `assistant/base.md`
- OQ: `assistant/specs/OPEN-QUESTIONS.md`
- Execute via `awp next`; Speckit defines / AWP ships

## Notes
Subtask · US2 · clarify: RRF equal weight

## Sub-tasks

## Activity
- 2026-11-27 15:05 — 2026-11-27 — awp next: 3.2 RRF done; start grounding T022–T026
- 2026-11-27 15:05 — Status reset — task 3.3 started
- 2026-11-27 15:04 — 2026-11-27 — awp next: 3.1 ingest done; start RRF retrieval T016–T021
- 2026-11-27 — Aligned to Speckit tasks refresh (T016–T021 + RRF)
- 2026-11-27 — Task created / prior refine

## Completed
[ ] Pending

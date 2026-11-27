# Task ID: 3.1
# Title: Foundation + ingest pipeline + CLI ingest
# Status: [x] Completed
# Priority: high
# Owner: Dev Team
# Estimated Effort: 5h
# Source: awp refine 2026-11-27 + Speckit tasks refresh post-clarify

## Description
Speckit T004–T007, T010–T015. Confirm 002 accepted; create dirs + deps + port stubs; implement ingest → Chroma/FTS5 under `assistant/data/index/` with path/heading/parent + hash cursor; thin CLI `ingest`.

## Dependencies
- [x] Task ID: 2.0

## Testing Instructions
Ingest once; `chunks_upserted > 0`; sample metadata has path+heading; re-ingest hash path; `assistant/tests/evaluation/test_ingest_smoke.py`

## Security Review
`framework/` and `presentation/` read-only; writes only under `assistant/` (index under `assistant/data/index/`).

## Risk Assessment
Scope creep into other phases; inventing framework content — refuse both.

## Acceptance Criteria
- [x] Dirs per 003 plan exist; index root gitignored
- [x] Port stubs match contract
- [x] Ingest upserts chunks with provenance metadata
- [x] Re-ingest detects changes via hash; `full_rebuild` wipe works
- [x] CLI ingest runnable
- [x] no framework writes

## Definition of Done
- [x] All acceptance criteria above are met
- [x] Testing Instructions verification done
- [x] Changes committed with AWP commit standard referencing task 3.1
- [x] Speckit T004–T007, T010–T015 ticked when done

## Measurable Outcomes
- **Verification Criteria**: Named artifacts/behaviours in acceptance criteria are demonstrable
- **Observable Outcomes**: Deliverables under `assistant/` only

## Speckit / design references
- Speckit `003-rag-grounding` T004, T005, T006, T007, T010, T011, T012, T013, T014, T015
- Canonical: `assistant/base.md`
- OQ: `assistant/specs/OPEN-QUESTIONS.md`
- Execute via `awp next`; Speckit defines / AWP ships

## Notes
Subtask · US1 MVP · clarify: index `assistant/data/index/`

## Sub-tasks

## Activity
- 2026-11-27 15:04 — 2026-11-27 — awp next: 3.1 ingest done; start RRF retrieval T016–T021
- 2026-11-27 15:04 — Status reset — task 3.2 started
- 2026-11-27 — awp next: ingest 375 chunks; pytest ingest smoke green
- 2026-11-27 15:00 — 2026-11-27 — awp next Phase 2: start foundation + ingest (T004–T015)
- 2026-11-27 — Aligned to Speckit tasks refresh (T004–T015)
- 2026-11-27 — Task created / prior refine

## Completed
[ ] Pending

# Task ID: 4.1
# Title: Hex lemo/ scaffold + relocate Phase 2 RAG + app DB
# Status: [x] Completed
# Priority: high
# Owner: Dev Team
# Estimated Effort: 5h
# Source: awp refine 2026-11-27 + Speckit tasks refresh post-clarify

## Description
Speckit T004–T008, T010–T012. Confirm 003; create `assistant/src/lemo/`; move/wrap Phase 2 RAG; ports; `lemo-app.sqlite` app_meta; composition + domain import lint + pyproject.

## Dependencies
- [x] Task ID: 3.0

## Testing Instructions
pytest architecture import lint; RAG tests still pass from new paths; app_meta opens

## Security Review
`framework/` and `presentation/` read-only; writes only under `assistant/`.

## Risk Assessment
Scope creep into other phases; inventing framework content — refuse both. Dual-tree risk — finish move in this card.

## Acceptance Criteria
- [x] Packages under `assistant/src/lemo/…`
- [x] Phase 2 code relocated/wrapped (no permanent dual tree)
- [x] `lemo-app.sqlite` + app_meta
- [x] Framework index remains `data/index/`
- [x] Domain has no MCP/Chroma imports (test)
- [x] Composition root wires adapters

## Definition of Done
- [x] All acceptance criteria above are met
- [x] Testing Instructions verification done
- [x] Changes committed with AWP commit standard referencing task 4.1
- [x] Speckit T004–T008, T010–T012 ticked when done

## Measurable Outcomes
- **Verification Criteria**: Named artifacts/behaviours in acceptance criteria are demonstrable
- **Observable Outcomes**: Deliverables under `assistant/` only

## Speckit / design references
- Speckit `004-mcp-hex-core` T004, T005, T006, T007, T008, T010, T011, T012
- Canonical: `assistant/base.md`
- Execute via `awp next`; Speckit defines / AWP ships

## Notes
Subtask · US1 · clarify: move into lemo/

## Sub-tasks

## Activity
- 2026-11-27 15:44 — 2026-11-27 — awp next: 4.1 done; start MCP stdio tools T013–T017
- 2026-11-27 15:44 — Status reset — task 4.2 started
- 2026-11-27 — awp next: lemo/ relocate + app_db + import lint; 12 tests green
- 2026-11-27 15:43 — 2026-11-27 — awp next Phase 3: start lemo/ hex + relocate RAG (T004–T012)
- 2026-11-27 — Aligned to Speckit tasks refresh (T004–T012)
- 2026-11-27 — Task created / prior refine

## Completed
[ ] Pending

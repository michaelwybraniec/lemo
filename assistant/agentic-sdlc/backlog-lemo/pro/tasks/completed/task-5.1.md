# Task ID: 5.1
# Title: Catalogue scaffold + rebuild concepts/relationships
# Status: [x] Completed
# Priority: high
# Owner: Dev Team
# Estimated Effort: 4h
# Source: awp refine 2026-11-27 + Speckit tasks refresh post-clarify

## Description
Speckit T004–T008, T010–T013. Confirm 002/004; scaffold `lemo` catalogue packages + `data/catalogue/`; models/ports/JSON adapter; rebuild concepts+relationships from MANIFEST/`002` (`type` + `manifest_kind`).

## Dependencies
- [x] Task ID: 4.0 (completed)

## Testing Instructions
Rebuild smoke: concepts > 0; sample has `source_path` + `manifest_kind`; no framework writes

## Security Review
`framework/` and `presentation/` read-only; writes only under `assistant/`.

## Risk Assessment
Scope creep into other phases; inventing framework content — refuse both.

## Acceptance Criteria
- [x] `lemo` catalogue packages + JSON store exist
- [x] Concepts/relationships rebuilt from MANIFEST/`002` only
- [x] `type` + `manifest_kind` populated per mapping
- [x] Rebuild tests green / `seed_blocked` when inspection missing

## Definition of Done
- [x] All acceptance criteria above are met
- [x] Testing Instructions verification done
- [x] Changes committed with AWP commit standard referencing task 5.1
- [x] Speckit T004–T008, T010–T013 ticked when done

## Measurable Outcomes
- **Verification Criteria**: Named artifacts/behaviours in acceptance criteria are demonstrable
- **Observable Outcomes**: Deliverables under `assistant/` only

## Speckit / design references
- Speckit `005-catalogue-skills` T004, T005, T006, T007, T008, T010, T011, T012, T013
- Canonical: `assistant/base.md`
- Execute via `awp next`; Speckit defines / AWP ships

## Notes
Subtask · US1 rebuild · clarify: rebuild not curated concepts

## Sub-tasks

## Activity
- 2026-11-27 16:16 — 2026-11-27 — awp next: 5.1 done; start browse/related MCP T020–T024
- 2026-11-27 16:16 — Status reset — task 5.2 started
- 2026-11-27 — Implemented rebuild + lemo catalogue scaffold T004–T013
- 2026-11-27 16:14 — 2026-11-27 — awp next: start 5.1 scaffold + rebuild T004–T013
- 2026-11-27 — Aligned to Speckit tasks refresh (T004–T008, T010–T013)
- 2026-11-27 — Task created / prior refine

## Completed
[x] Done 2026-11-27 — rebuild 67 concepts / 78 relationships

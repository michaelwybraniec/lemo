# Task ID: 5.0
# Title: Phase 4: Knowledge catalogue and skills discovery
# Status: [x] Completed
# Priority: high
# Owner: Dev Team
# Estimated Effort: 12h
# Source: awp refine 2026-11-27 + Speckit tasks refresh post-clarify

## Description
Parent for Speckit `005-catalogue-skills`. Complete when 5.1–5.4 done.
Clarify: curated skills; JSON+optional SQLite; MANIFEST/`002` rebuild; `type`+`manifest_kind`; Workflow deferred.

## Dependencies
- [x] Task ID: 4.0 (completed)

## Testing Instructions
Browse sample id; related inferred labelled; discover ⊆ curated skills only

## Security Review
`framework/` and `presentation/` read-only; writes only under `assistant/`.

## Risk Assessment
Scope creep into other phases; inventing framework content — refuse both.

## Acceptance Criteria
- [x] Subtasks 5.1–5.4 complete
- [x] browse/related + skills discover demonstrable
- [x] inferred labelled; skills curated with framework_refs
- [x] no framework/presentation diffs

## Definition of Done
- [x] All acceptance criteria above are met
- [x] Testing Instructions verification done
- [ ] Changes committed with AWP commit standard referencing task 5.0

## Measurable Outcomes
- **Verification Criteria**: Named artifacts/behaviours in acceptance criteria are demonstrable
- **Observable Outcomes**: Deliverables under `assistant/` only

## Speckit / design references
- Speckit `005-catalogue-skills` T004–T008, T010–T013, T020–T024, T030–T034, T040–T046
- Map: **5.1**←T004–T008,T010–T013 · **5.2**←T020–T024 · **5.3**←T030–T034 · **5.4**←T040–T046
- Canonical: `assistant/base.md`
- Execute via `awp next`; Speckit defines / AWP ships

## Notes
Parent · Phase 4

## Sub-tasks
- [x] Task ID: 5.1
- [x] Task ID: 5.2
- [x] Task ID: 5.3
- [x] Task ID: 5.4

## Activity
- 2026-11-27 16:50 — Phase 4 parent complete; children 5.1–5.4 shipped
- 2026-11-27 17:56 — Phase 4 parent complete; children 5.1–5.4 shipped (9ed4121, dbeecfb, 12736f9, 72141ab)
- 2026-11-27 16:50 — 5.4 committed 72141ab; start Phase 4 parent rollup 5.0
- 2026-11-27 16:13 — Task started (backlog_sync)
- 2026-11-27 — Aligned to Speckit tasks refresh (post-clarify plan/tasks)
- 2026-11-27 — Task created / prior refine

## Completed
[ ] Pending

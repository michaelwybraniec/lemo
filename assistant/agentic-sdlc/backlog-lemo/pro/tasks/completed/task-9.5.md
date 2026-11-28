# Task ID: 9.5
# Title: US5 — Local-only applicability (Dim 12 / Phase 5 N/A)
# Status: [x] Completed
# Priority: medium
# Owner: Dev Team
# Estimated Effort: 2h
# Source: Speckit 009 T050–T056

## Description
Applicability marks; local-only → out_of_scope for Dim 12 / Phase 5; suppress false packaging gaps.

## Dependencies
- [ ] Task ID: 9.1

## Testing Instructions
quickstart US5; test_applicability.py

## Security Review
Heuristic only; production products must not get blanket N/A.

## Acceptance Criteria
- [ ] body.applicability with enum statuses
- [ ] local_only_tool fixture → out_of_scope
- [ ] production-shaped case not blanket N/A
- [ ] markdown renders applicability

## Definition of Done
- [ ] Acceptance + tests; commit feat(lemo 9.5); Kanban Completed

## Speckit / design references
- specs/009 US5 · research R6

## Activity
- 2026-11-28 16:54 — 9.5 done 04e93b5; start 9.6 docs + SPECS close
- 2026-11-28 16:54 — Status reset — task 9.6 started
- 2026-11-28 16:53 — 9.4 done 3749b65; start 9.5 local-only applicability
- 2026-11-28 — Queued

## Completed
[ ] Pending

# Task ID: 9.2
# Title: US2 — Split repo-covered vs framework context
# Status: [x] Completed
# Priority: high
# Owner: Dev Team
# Estimated Effort: 3h
# Source: Speckit 009 T020–T027

## Description
body.covered = repo-backed only; retrieval → framework_context; markdown distinct sections; local_evidence_paths on covered.

## Dependencies
- [ ] Task ID: 9.1

## Testing Instructions
quickstart US2; tests/deliverables/test_framework_context.py

## Security Review
No framework writes.

## Acceptance Criteria
- [ ] framework_context populated from hits
- [ ] covered has no scorecard dump text
- [ ] markdown sections distinct; validate_deliverable OK

## Definition of Done
- [ ] Acceptance + tests; commit feat(lemo 9.2); Kanban Completed

## Speckit / design references
- specs/009 US2 · research R2

## Activity
- 2026-11-28 16:52 — 9.2 done e9efcdf; start 9.3 depth-2 allowlist
- 2026-11-28 16:52 — Status reset — task 9.3 started
- 2026-11-28 16:52 — 9.1 done c32c89a; start 9.2 covered vs framework_context
- 2026-11-28 — Queued

## Completed
[ ] Pending

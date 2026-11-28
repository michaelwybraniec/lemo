# Task ID: 9.3
# Title: US3 — Depth-2 allowlisted local evidence
# Status: [x] Completed
# Priority: high
# Owner: Dev Team
# Estimated Effort: 3h
# Source: Speckit 009 T030–T037

## Description
Collect allowlisted basenames at depth 0..2; skip heavy dirs; nested compose visible from mono root.

## Dependencies
- [ ] Task ID: 9.0

## Testing Instructions
quickstart US3; test_allowlist_depth.py; test_repo_path_depth.py

## Security Review
Symlink escape refuse; RO under repo_path.

## Acceptance Criteria
- [ ] Nested allowlisted files in local_evidence
- [ ] Skip node_modules/.git/venv etc.
- [ ] RO attest; quickstart US3

## Definition of Done
- [ ] Acceptance + tests; commit feat(lemo 9.3); Kanban Completed

## Speckit / design references
- specs/009 US3 · research R3

## Activity
- 2026-11-28 16:53 — 9.3 done 3f7ea86; start 9.4 version + concepts
- 2026-11-28 16:53 — Status reset — task 9.4 started
- 2026-11-28 16:52 — 9.2 done e9efcdf; start 9.3 depth-2 allowlist
- 2026-11-28 — Queued

## Completed
[ ] Pending

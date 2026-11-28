# Task ID: 9.4
# Title: US4 — Framework version + in-scope concepts
# Status: [x] Completed
# Priority: medium
# Owner: Dev Team
# Estimated Effort: 2h
# Source: Speckit 009 T040–T046

## Description
framework_version from MANIFEST (options override); derive in_scope_concepts from situation + hits.

## Dependencies
- [ ] Task ID: 9.2

## Testing Instructions
quickstart US4; test_framework_version.py; test_in_scope_concepts.py

## Security Review
Read MANIFEST only; no invent version.

## Acceptance Criteria
- [ ] version ≠ unknown when MANIFEST readable
- [ ] concepts non-empty for Phase 1 / Dim 12 situation
- [ ] options.framework_version overrides

## Definition of Done
- [ ] Acceptance + tests; commit feat(lemo 9.4); Kanban Completed

## Speckit / design references
- specs/009 US4 · research R4–R5

## Activity
- 2026-11-28 16:53 — 9.4 done 3749b65; start 9.5 local-only applicability
- 2026-11-28 16:53 — Status reset — task 9.5 started
- 2026-11-28 16:53 — 9.3 done 3f7ea86; start 9.4 version + concepts
- 2026-11-28 — Queued

## Completed
[ ] Pending

# Task ID: 8.1
# Title: US1 — Refuse bare remote repo URLs on gap_analysis
# Status: [ ] Pending
# Priority: high
# Owner: Dev Team
# Estimated Effort: 3h
# Source: Speckit 008 T010–T016 · MVP

## Description
Wire URL detection into DeliverableService: remote URL without usable repo_path → `remote_repo_url_without_path`; no INDEX append. Tests + quickstart US1.

## Dependencies
- [ ] Task ID: 8.0

## Testing Instructions
pytest tests/deliverables/test_url_detect.py test_remote_url_refuse.py; quickstart US1 script.

## Security Review
No network calls on refuse path.

## Acceptance Criteria
- [ ] Refuse code when GitHub URL in situation and no repo_path
- [ ] URL + valid repo_path does not refuse solely for URL (path may still fail in 8.2)
- [ ] No INDEX append on refuse
- [ ] Eval/ship-gate lightweight case
- [ ] Speckit T010–T016 done

## Definition of Done
- [ ] Acceptance + tests green
- [ ] Commit `feat(lemo 8.1): …`
- [ ] Kanban Completed

## Speckit / design references
- US1 · SC-001 · FR-008-001

## Activity
- 2026-11-28 — Task created

## Completed
[ ] Pending

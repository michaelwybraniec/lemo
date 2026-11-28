# Task ID: 8.2
# Title: US2 — Local repo_path thin evidence on gap_analysis
# Status: [x] Completed
# Priority: high
# Owner: Dev Team
# Estimated Effort: 4h
# Source: Speckit 008 T020–T028

## Description
RepoEvidenceService: resolve absolute dir, root allowlist reads, LocalEvidenceRef; integrate into gap_analysis body; RO attest; fixture mini_repo.

## Dependencies
- [ ] Task ID: 8.1

## Testing Instructions
pytest test_repo_path*.py; quickstart US2; validate_deliverable on generated JSON.

## Security Review
Read-only under repo_path; symlink escape → repo_path_forbidden; no framework writes.

## Acceptance Criteria
- [ ] options.repo_path absolute dir works; missing → repo_path_missing
- [ ] body.local_evidence populated from allowlist
- [ ] framework sources remain framework-only
- [ ] Fixture unchanged after generate
- [ ] Speckit T020–T028 done

## Definition of Done
- [ ] Acceptance + tests green
- [ ] Commit `feat(lemo 8.2): …`
- [ ] Kanban Completed

## Speckit / design references
- US2 · SC-002 · FR-008-002–005

## Activity
- 2026-11-28 16:10 — 8.2 done 696547d; start 8.3 codebase skill
- 2026-11-28 16:10 — Status reset — task 8.3 started
- 2026-11-28 16:08 — 8.1 done 2340fd7; start 8.2 repo_path evidence
- 2026-11-28 — Task created

## Completed
[ ] Pending

# Task ID: 8.0
# Title: Foundation — refuse codes, URL detect, gap schema local_evidence
# Status: [x] Completed
# Priority: high
# Owner: Dev Team
# Estimated Effort: 2h
# Source: Speckit 008 tasks.md T004–T008 · awp auto 8.0-8.5 2026-11-28

## Description
Speckit T004–T008. Confirm 006 shipped; add refuse code helpers; remote URL detection module; extend gap_analysis schema with optional body.local_evidence + body.repo_path; stub error codes in mcp-capability-catalogue.md.

## Dependencies
- [x] Task ID: 7.0 (completed)

## Testing Instructions
Import url_detect + refuse helpers; schema still validates existing gap_analysis fixtures; generate behaviour unchanged until 8.1.

## Security Review
No remote fetch; no framework writes.

## Risk Assessment
Schema break on existing exports — additive properties only.

## Acceptance Criteria
- [ ] Refuse code helpers present under domain
- [ ] `application/repo_evidence/url_detect.py` detects github/gitlab/bitbucket/SSH
- [ ] gap_analysis.schema.json body allows optional local_evidence + repo_path
- [ ] mcp-capability-catalogue.md lists 008 refuse codes (stubs OK)

## Definition of Done
- [ ] Acceptance criteria met
- [ ] Committed `feat(lemo 8.0): …` or `chore(lemo 8.0): …`
- [ ] Speckit T004–T008 ticked
- [ ] Kanban → Completed

## Speckit / design references
- `specs/008-repo-grounded-assessment/tasks.md` T004–T008
- contracts/repo-grounded-gap-analysis.md · data-model.md

## Activity
- 2026-11-28 16:08 — 8.0 done bb7ab7a; start 8.1 US1 refuse remote URL
- 2026-11-28 16:08 — Status reset — task 8.1 started
- 2026-11-28 16:07 — awp next: start 8.0 foundation
- 2026-11-28 — Task created for Phase 7 / Speckit 008

## Completed
[ ] Pending

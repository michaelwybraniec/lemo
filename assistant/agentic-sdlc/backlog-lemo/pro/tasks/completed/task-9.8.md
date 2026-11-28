# Task ID: 9.8
# Title: Evidence fidelity polish — exclude framework/, credit manifests, concept keywords
# Status: [x] Completed
# Priority: high
# Owner: Dev Team
# Estimated Effort: 2h
# Source: post-009 usability (91ccacaf export)

## Description
1) Skip `framework/` during allowlisted evidence walk when assessing a monorepo root.
2) Credit `pyproject.toml` + Dockerfile/compose as covered product signals (not Dim 12 gaps).
3) Derive in_scope_concepts from situation keywords (Dim 8/9/12); do not invent Dim from unrelated retrieval paths.

## Dependencies
- [x] Task ID: 9.6

## Testing Instructions
repo_path=lemo root → no framework/* in local_evidence; covered mentions pyproject and/or docker; situation with engineering excellence / business alignment / technical operations → concepts include dimension:8/9/12.

## Security Review
Read-only; no framework writes.

## Acceptance Criteria
- [ ] `framework/` dir skipped in RepoEvidenceService walk
- [ ] gap_synth credits pyproject + packaging files without Dim 12 refs
- [ ] provenance keyword map for Dim 8/9/12; path dims only when situation supports
- [ ] Tests green

## Definition of Done
- [ ] Acceptance + tests; commit feat(lemo 9.8); Kanban Completed

## Activity
- 2026-11-28 17:09 — 9.8 evidence fidelity polish shipped
- 2026-11-28 17:08 — start 9.8 evidence fidelity polish
- 2026-11-28 — Queued after 009 retest

## Completed
[ ] Pending

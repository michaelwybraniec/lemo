# Task ID: 8.7
# Title: Local-evidence → concrete Phase 1 / Dimensions gaps
# Status: [x] Completed
# Priority: high
# Owner: Dev Team
# Estimated Effort: 3h
# Source: post-008 usability — gap_analysis empty gaps / raw retrieval dump

## Description
When `options.repo_path` yields `local_evidence`, synthesize concrete gap/covered items tied to Phase 1 and Dimensions 8/9/12 (and Phase 3 testing standards) — not empty gaps + glossary noise. Keep framework_refs on every gap; never invent market claims.

## Dependencies
- [x] Task ID: 8.2
- [x] Task ID: 8.5

## Testing Instructions
Fixture mini_repo + Nuxt-like package.json → gaps non-empty with framework_refs; covered includes local stack summary; market abstain still works.

## Security Review
Read-only evidence; no new network; no framework writes.

## Acceptance Criteria
- [ ] Module maps allowlisted evidence → gap/covered items with framework_refs
- [ ] Wired into DeliverableService `_generate_gap_analysis`
- [ ] Gaps non-empty when local evidence present (typical open-source Nuxt/app signals)
- [ ] Tests in `tests/deliverables/`
- [ ] Speckit 008 tasks / SPECS note for 8.7

## Definition of Done
- [ ] Acceptance + tests green
- [ ] Commit `feat(lemo 8.7): …`
- [ ] Kanban Completed

## Speckit / design references
- Follow-on to `008-repo-grounded-assessment` US2/US5
- Framework: Phase 01, Dim-08, dim-09, dim-12, Phase 03

## Activity
- 2026-11-28 16:21 — 8.7 local-evidence gap synth shipped
- 2026-11-28 16:20 — awp next: start 8.7 local-evidence gap synthesis
- 2026-11-28 — Queued after thin gap_analysis usability review

## Completed
[ ] Pending

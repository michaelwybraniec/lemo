# Task ID: 9.9
# Title: Reconcile in_scope_concepts with applicability out_of_scope
# Status: [x] Completed
# Priority: medium
# Owner: Dev Team
# Estimated Effort: 1h
# Source: post-9.8 retest (168ad3e1) — Dim 12 in concepts but out_of_scope

## Description
After applicability is computed, remove (or never emit) in_scope_concepts entries whose scope is marked out_of_scope (e.g. dimension:12, phase:5).

## Dependencies
- [x] Task ID: 9.8

## Testing Instructions
Local-only lemo root + situation naming Dim 12 → applicability out_of_scope for dimension:12 and phase:5; those labels absent from in_scope_concepts; Dim 8/9 remain when keyword-mapped.

## Acceptance Criteria
- [ ] DeliverableService reconciles concepts vs applicability
- [ ] Tests cover Dim 12 dropped when out_of_scope
- [ ] CHANGELOG Unreleased bullet

## Definition of Done
- [ ] feat(lemo 9.9) commit; Kanban Completed

## Activity
- 2026-11-28 17:21 — 9.9 reconcile concepts vs applicability shipped
- 2026-11-28 17:20 — start 9.9 reconcile concepts vs applicability
- 2026-11-28 — Queued

## Completed
[ ] Pending

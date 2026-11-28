# Task ID: 9.0
# Title: Foundation — gap fidelity schema, fixtures, mapping stub
# Status: [x] Completed
# Priority: high
# Owner: Dev Team
# Estimated Effort: 2h
# Source: Speckit 009 tasks.md T004–T009 · awp auto 9.0-9.6 2026-11-28

## Description
Speckit T004–T009. Confirm 008 shipped; extend gap_analysis schema (framework_context, applicability, coveredItem.local_evidence_paths); Dim-mapping stub module; fixtures mono_nested + local_only_tool; catalogue stub notes.

## Dependencies
- [x] Task ID: 8.7 (completed)

## Testing Instructions
Schema still validates existing gap_analysis fixtures; generate behaviour unchanged until 9.1.

## Security Review
No remote fetch; no framework writes; fixtures under assistant/tests only.

## Acceptance Criteria
- [ ] gap_analysis.schema.json additive body fields per data-model.md
- [ ] mapping.py (or gap_synth helpers) documents packaging ≠ Dim 12
- [ ] fixtures mono_nested + local_only_tool present
- [ ] mcp-capability-catalogue.md stub for 009

## Definition of Done
- [ ] Acceptance criteria met
- [ ] Committed with task id 9.0
- [ ] Speckit T004–T009 ticked
- [ ] Kanban → Completed

## Speckit / design references
- `specs/009-gap-evidence-fidelity/tasks.md` T004–T009
- contracts/gap-evidence-fidelity.md · data-model.md

## Activity
- 2026-11-28 16:51 — 9.0 done d417512; start 9.1 Dim mapping
- 2026-11-28 16:51 — Status reset — task 9.1 started
- 2026-11-28 16:50 — awp auto 9.0-9.6: start 9.0 foundation
- 2026-11-28 — Task created for Phase 8 / Speckit 009

## Completed
[ ] Pending

# Task ID: 7.0
# Title: Phase 6: Packaging, security, diagnostics, QA hardening
# Status: [x] Completed
# Priority: high
# Owner: Dev Team
# Estimated Effort: 12h
# Source: awp refine 2026-11-27 + Speckit tasks refresh post-clarify

## Description
Parent for Speckit `007-packaging-ops-qa`. Complete when 7.1–7.5 done.
Clarify: release tags only; content-hash local-mod; Desktop MCP document-only; confidential MCP redacted; pytest eval ship gate.

## Dependencies
- [x] Task ID: 6.0 (completed)

## Testing Instructions
install.md both paths + Desktop snippet; diagnostics + content-hash mods; pytest eval; confidential redaction; no silent overwrite

## Security Review
`framework/` and `presentation/` read-only; writes only under `assistant/`.

## Risk Assessment
Scope creep into other phases; inventing framework content — refuse both.

## Acceptance Criteria
- [x] Subtasks 7.1–7.5 complete
- [x] Docker + non-Docker documented/runnable; Desktop document-only
- [x] eval suite (pytest gate) + diagnostics + tag-pinned updates demonstrable
- [x] confidential redacted on MCP; no silent overwrite of local mods
- [x] no framework/presentation diffs

## Definition of Done
- [x] All acceptance criteria above are met
- [x] Testing Instructions verification done
- [x] Changes committed with AWP commit standard referencing task 7.0

## Measurable Outcomes
- **Verification Criteria**: Named artifacts/behaviours in acceptance criteria are demonstrable
- **Observable Outcomes**: Deliverables under `assistant/` only

## Speckit / design references
- Speckit `007-packaging-ops-qa` T004–T008, T010–T012, T020–T024, T030–T038, T040–T045, T050–T056
- Map: **7.1**←T004–T008,T010–T012 · **7.2**←T020–T024 · **7.3**←T030–T038 · **7.4**←T040–T045 · **7.5**←T050–T056
- Canonical: `assistant/base.md` §13–§18
- Execute via `awp next`; Speckit defines / AWP ships

## Notes
Parent · Phase 6

## Sub-tasks
- [x] Task ID: 7.1
- [x] Task ID: 7.2
- [x] Task ID: 7.3
- [x] Task ID: 7.4
- [x] Task ID: 7.5

## Activity
- 2026-11-27 17:37 — 2026-11-27 — Phase 6 closed; commit 3502d21; 007 shipped
- 2026-11-27 17:37 — Phase 6 parent close; children 7.1–7.5 shipped (873b0db…d4ddd53)
- 2026-11-27 17:37 — 2026-11-27 — 7.5 committed d4ddd53 (OQ SC ADR-0006); start parent Phase 6 close
- 2026-11-27 — Aligned to Speckit tasks refresh (post-clarify plan/tasks)
- 2026-11-27 — Task created / prior refine

## Completed
[ ] Pending

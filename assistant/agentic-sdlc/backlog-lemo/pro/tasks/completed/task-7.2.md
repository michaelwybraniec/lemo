# Task ID: 7.2
# Title: Native install scripts + document-only Desktop MCP
# Status: [x] Completed
# Priority: high
# Owner: Dev Team
# Estimated Effort: 3h
# Source: awp refine 2026-11-27 + Speckit tasks refresh post-clarify

## Description
Speckit T020–T024. First-class non-Docker scripts (macOS/Linux/Windows); install.md native + parity; Claude Desktop MCP **document-only** snippet (no installer writes Desktop config).

## Dependencies
- [ ] Task ID: 7.1

## Testing Instructions
Follow install.md native dry-run; Desktop snippet present; grep confirms no auto-register claim

## Security Review
`framework/` and `presentation/` read-only; writes only under `assistant/`.

## Risk Assessment
Scope creep into other phases; inventing framework content — refuse both.

## Acceptance Criteria
- [ ] install scripts for macOS/Linux/Windows present
- [ ] non-Docker path first-class in install.md
- [ ] Desktop MCP snippet document-only (clarify lock)

## Definition of Done
- [ ] All acceptance criteria above are met
- [ ] Testing Instructions verification done
- [ ] Changes committed with AWP commit standard referencing task 7.2
- [ ] Speckit T020–T024 ticked when done

## Measurable Outcomes
- **Verification Criteria**: Named artifacts/behaviours in acceptance criteria are demonstrable
- **Observable Outcomes**: Deliverables under `assistant/` only

## Speckit / design references
- Speckit `007-packaging-ops-qa` T020, T021, T022, T023, T024
- Canonical: `assistant/base.md`
- Execute via `awp next`; Speckit defines / AWP ships

## Notes
Subtask · US1 native · clarify: Desktop document-only

## Sub-tasks

## Activity
- 2026-11-27 17:34 — 2026-11-27 — 7.2 committed 257940a; start security/diagnostics/updates T030–T038
- 2026-11-27 17:34 — Status reset — task 7.3 started
- 2026-11-27 17:33 — 2026-11-27 — 7.1 committed 873b0db; start native install + Desktop document-only T020–T024
- 2026-11-27 — Aligned to Speckit tasks refresh (T020–T024)
- 2026-11-27 — Task created / prior refine

## Completed
[ ] Pending

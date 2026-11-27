# Task ID: 7.3
# Title: Security + content-hash local-mod + diagnostics + tag updates
# Status: [x] Completed
# Priority: high
# Owner: Dev Team
# Estimated Effort: 4h
# Source: awp refine 2026-11-27 + Speckit tasks refresh post-clarify

## Description
Speckit T030–T038. RO allowlist + secret scrub; content-hash inventory vs pinned **release tag** manifest; DiagnosticReport + MCP; UpdatePreview never silent-overwrite; confidential MCP redaction; security tests.

## Dependencies
- [ ] Task ID: 7.2

## Testing Instructions
diagnostics shows tag + local mods without git; update preview requires confirm; confidential INDEX redacted; write-deny tests green

## Security Review
`framework/` and `presentation/` read-only; writes only under `assistant/`.

## Risk Assessment
Scope creep into other phases; inventing framework content — refuse both.

## Acceptance Criteria
- [ ] content-hash local-mod (no git required)
- [ ] updates from release tags only; no silent overwrite
- [ ] diagnostics includes versions + local-mod
- [ ] secrets not logged; framework RO enforced
- [ ] confidential MCP redacted (id/type/sensitivity only)

## Definition of Done
- [ ] All acceptance criteria above are met
- [ ] Testing Instructions verification done
- [ ] Changes committed with AWP commit standard referencing task 7.3
- [ ] Speckit T030–T038 ticked when done

## Measurable Outcomes
- **Verification Criteria**: Named artifacts/behaviours in acceptance criteria are demonstrable
- **Observable Outcomes**: Deliverables under `assistant/` only

## Speckit / design references
- Speckit `007-packaging-ops-qa` T030, T031, T032, T033, T034, T035, T036, T037, T038
- Canonical: `assistant/base.md`
- Execute via `awp next`; Speckit defines / AWP ships

## Notes
Subtask · US2 · clarify: tags-only; content-hash; confidential redact

## Sub-tasks

## Activity
- 2026-11-27 17:35 — 2026-11-27 — 7.3 committed abea917; start eval suite + docs T040–T045
- 2026-11-27 17:35 — Status reset — task 7.4 started
- 2026-11-27 17:34 — 2026-11-27 — 7.2 committed 257940a; start security/diagnostics/updates T030–T038
- 2026-11-27 — Aligned to Speckit tasks refresh (T030–T038)
- 2026-11-27 — Task created / prior refine

## Completed
[ ] Pending

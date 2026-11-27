# Task ID: 5.3
# Title: Curated skills + NL discover + MCP
# Status: [x] Completed
# Priority: high
# Owner: Dev Team
# Estimated Effort: 4h
# Source: awp refine 2026-11-27 + Speckit tasks refresh post-clarify

## Description
Speckit T030–T034. Curated `skills.json` with mandatory `framework_refs`; validate/load/discover (ranks curated only); MCP `skills_discover` + prompt; no Workflow entity (optional `steps` only).

## Dependencies
- [ ] Task ID: 5.2

## Testing Instructions
Reject invalid skill; discover ⊆ curated; no fabricated skill ids

## Security Review
`framework/` and `presentation/` read-only; writes only under `assistant/`.

## Risk Assessment
Scope creep into other phases; inventing framework content — refuse both.

## Acceptance Criteria
- [x] schema/load rejects skills without `framework_refs`
- [x] discover returns ranked curated skills with refs
- [x] MCP `skills_discover` + prompt live
- [x] no first-class Workflow API

## Definition of Done
- [x] All acceptance criteria above are met
- [x] Testing Instructions verification done
- [ ] Changes committed with AWP commit standard referencing task 5.3
- [x] Speckit T030–T034 ticked when done

## Measurable Outcomes
- **Verification Criteria**: Named artifacts/behaviours in acceptance criteria are demonstrable
- **Observable Outcomes**: Deliverables under `assistant/` only

## Speckit / design references
- Speckit `005-catalogue-skills` T030, T031, T032, T033, T034
- Canonical: `assistant/base.md`
- Execute via `awp next`; Speckit defines / AWP ships

## Notes
Subtask · US2 · clarify: curated skills only

## Sub-tasks

## Activity
- 2026-11-27 16:47 — 5.3 committed 12736f9; start docs §4.4 + OQ + handoff T040–T046
- 2026-11-27 16:47 — Status reset — task 5.4 started
- 2026-11-27 17:50 — Shipped curated skills.json + SkillsService + skills_discover MCP/prompt; pytest skills+mcp green
- 2026-11-27 16:45 — 2026-11-27 — awp next: 5.2 done; start curated skills + discover T030–T034
- 2026-11-27 — Aligned to Speckit tasks refresh (T030–T034)
- 2026-11-27 — Task created / prior refine

## Completed
[ ] Pending

# Task ID: 5.2
# Title: Browse / related + MCP catalogue tools
# Status: [~] In Progress
# Priority: high
# Owner: Dev Team
# Estimated Effort: 3h
# Source: awp refine 2026-11-27 + Speckit tasks refresh post-clarify

## Description
Speckit T020–T024. CataloguePort browse/get/related; MCP `catalogue_browse` / `catalogue_get_related` + `lemo://catalogue/{id}`; inferred labelling tests; extend TOOL_REGISTRY / catalogue_match.

## Dependencies
- [ ] Task ID: 5.1

## Testing Instructions
related() on known id returns labelled inferred edges; browse fields present; registry match green

## Security Review
`framework/` and `presentation/` read-only; writes only under `assistant/`.

## Risk Assessment
Scope creep into other phases; inventing framework content — refuse both.

## Acceptance Criteria
- [ ] browse + related work
- [ ] inferred edges labelled (`provenance` + `label_for_ui`)
- [ ] MCP tools + resource live
- [ ] capability catalogue / health match includes new tools

## Definition of Done
- [ ] All acceptance criteria above are met
- [ ] Testing Instructions verification done
- [ ] Changes committed with AWP commit standard referencing task 5.2
- [ ] Speckit T020–T024 ticked when done

## Measurable Outcomes
- **Verification Criteria**: Named artifacts/behaviours in acceptance criteria are demonstrable
- **Observable Outcomes**: Deliverables under `assistant/` only

## Speckit / design references
- Speckit `005-catalogue-skills` T020, T021, T022, T023, T024
- Canonical: `assistant/base.md`
- Execute via `awp next`; Speckit defines / AWP ships

## Notes
Subtask · US1 browse · SC-001/SC-002

## Sub-tasks

## Activity
- 2026-11-27 16:16 — 2026-11-27 — awp next: 5.1 done; start browse/related MCP T020–T024
- 2026-11-27 — Aligned to Speckit tasks refresh (T020–T024)
- 2026-11-27 — Task created / prior refine

## Completed
[ ] Pending

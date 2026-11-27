# Task ID: 7.1
# Title: Scaffold + Docker/Compose with RO framework mounts
# Status: [x] Completed
# Priority: high
# Owner: Dev Team
# Estimated Effort: 3h
# Source: awp refine 2026-11-27 + Speckit tasks refresh post-clarify

## Description
Speckit T004–T008, T010–T012. Confirm 006 shipped; scaffold docker/scripts/docs/ops domain; Dockerfile + compose with data/outputs mounts and framework RO; document Docker path in install.md.

## Dependencies
- [x] Task ID: 6.0 (completed)

## Testing Instructions
compose config validates; framework mount RO; dirs exist under assistant/

## Security Review
`framework/` and `presentation/` read-only; writes only under `assistant/`.

## Risk Assessment
Scope creep into other phases; inventing framework content — refuse both.

## Acceptance Criteria
- [ ] ops domain stubs + dirs scaffolded
- [ ] Dockerfile + compose present
- [ ] data/outputs mountable; framework mounted RO
- [ ] Docker section in install.md

## Definition of Done
- [ ] All acceptance criteria above are met
- [ ] Testing Instructions verification done
- [ ] Changes committed with AWP commit standard referencing task 7.1
- [ ] Speckit T004–T008, T010–T012 ticked when done

## Measurable Outcomes
- **Verification Criteria**: Named artifacts/behaviours in acceptance criteria are demonstrable
- **Observable Outcomes**: Deliverables under `assistant/` only

## Speckit / design references
- Speckit `007-packaging-ops-qa` T004, T005, T006, T007, T008, T010, T011, T012
- Canonical: `assistant/base.md`
- Execute via `awp next`; Speckit defines / AWP ships

## Notes
Subtask · US1 Docker · clarify: tags/hash/Desktop later cards

## Sub-tasks

## Activity
- 2026-11-27 17:33 — 2026-11-27 — 7.1 committed 873b0db; start native install + Desktop document-only T020–T024
- 2026-11-27 17:33 — Status reset — task 7.2 started
- 2026-11-27 17:31 — 2026-11-27 — awp next Phase 6: start Docker scaffold T004–T012
- 2026-11-27 — Aligned to Speckit tasks refresh (T004–T012)
- 2026-11-27 — Task created / prior refine

## Completed
[ ] Pending

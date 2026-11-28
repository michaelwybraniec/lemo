# Quickstart: Lemo program sequence (001)

## Prerequisites

- Work only under `assistant/`
- Never modify `framework/` or `presentation/`
- Speckit project root = `assistant/`
- AWP backlog = `agentic-sdlc/backlog-lemo/pro`

## Finish state of 001

After this quickstart’s “done” checklist, `001` is complete as **program orchestration**. Product code starts at `002`.

### Done checklist for 001

- [x] `spec.md` + clarifications
- [x] `plan.md` (this program plan)
- [x] `research.md`, `data-model.md`, `contracts/`, this `quickstart.md`
- [x] `tasks.md` (orchestration tasks only)
- [ ] AWP tasks refined to cite `002`–`007` (handoff T012–T016)

## Day-to-day loop (after 001)

1. Set `.specify/feature.json` → next feature (`002`, then `003`, …).
2. Speckit: `/speckit-plan` → `/speckit-tasks` for that feature only.
3. Ensure AWP tasks cite that feature.
4. Execute with **`awp next`** (one task → one commit).  
   **Do not** also run `/speckit-implement` on the same workstream.
5. Human gates: after specify/plan; after Phase 1 relationship inspection report; reject writes to `framework/` / `presentation/`.

## Chronology

See [../SPECS.md](../SPECS.md).

| Next | Feature |
|------|---------|
| 1 | `002-framework-inspection` |
| 2 | `003-rag-grounding` |
| 3 | `004-mcp-hex-core` |
| 4 | `005-catalogue-skills` |
| 5 | `006-capabilities-deliverables` |
| 6 | `007-packaging-ops-qa` |

## Design source

Complete, not shortened: [design-source/base.md](./design-source/base.md) → `specs/_shared/design-source/base.md` ≡ `assistant/base.md`.

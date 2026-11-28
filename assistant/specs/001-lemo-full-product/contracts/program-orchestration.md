# Contract: Program orchestration (001)

## Purpose

Defines how program feature `001` relates to delivery features `002`–`007` and to AWP so agents do not drop `base.md` context or dual-execute.

## Invariants

1. **Completeness**: Decided requirements in `assistant/base.md` remain in force. Phase specs may sequence work; they must not cancel undecided-elsewhere requirements.
2. **Authority order**: `base.md` (design) > program `001` spec/plan > phase spec `00N` for conflicts on decided content.
3. **Execution**: AWP `awp next` is the sole day-to-day executor for delivery commits. Speckit implement must not run in parallel on the same workstream.
4. **Paths**: All writes under `assistant/`. No writes to `framework/` or `presentation/`.
5. **Grounding**: Always abstain outside framework coverage.
6. **Relationships**: Mixed model; inferred labelled.
7. **Runtime**: Docker preferred; non-Docker first-class.

## Interfaces between features

| From | To | Handoff |
|------|----|---------|
| 001 | 002–007 | Program FR map, data-model sketch, chronology, constitution |
| 002 | 003–005 | Inspection report under `assistant/docs/` (explicit vs implicit evidence) |
| 003 | 004+ | Ingest/index/retrieval + grounding/abstention behaviour |
| 004 | 005–007 | MCP hex core + health; ports for later adapters |
| 005 | 006 | Catalogue + skills discovery surfaces |
| 006 | 007 | Deliverable schemas/exports for packaging/QA |
| Speckit tasks | AWP tasks | Each AWP task cites `specs/00N-…` (and Speckit task id when present) |

## Non-goals for 001

- Implementing RAG, MCP server, catalogue UI/tools, deliverable generators, or installers inside `001`
- Replacing phase `/speckit-plan` runs
- Shortening or forking away from full `base.md`

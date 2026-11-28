# Research: Lemo Program (001)

**Date**: 2026-11-27  
**Purpose**: Resolve program-level unknowns for orchestration planning. Phase-specific research (embeddings, chunking, MCP client quirks, etc.) belongs in features `002`–`007`.

## Decisions already locked (from design + clarifications)

| Topic | Decision | Source |
|-------|----------|--------|
| Product | Full Lemo, AWP `pro` | base.md §19, §22 |
| Client | Claude Desktop + local MCP stdio | §19 |
| Architecture | Hexagonal modular monolith | §11, §19 |
| Retrieval | Hybrid metadata-aware hierarchical RAG first | §6, §19 |
| Stores | ChromaDB + SQLite roles | §12, §19 |
| Grounding | Framework-only; always abstain outside | §5; clarification Q2 |
| Relationships | Mixed explicit/implicit; inferred labelled | clarification Q1 |
| Packaging | Docker preferred; first-class non-Docker | §14; clarification Q3 |
| Paths | `assistant/` only; `framework/` RO; `presentation/` untouched | §22, constitution |
| Workflow | Speckit defines; AWP ships; no dual-execute | README, SPECS, §22.1 |

## Deferred to phase research (not blocking 001)

| Topic | Owner feature | Notes |
|-------|---------------|-------|
| Exact framework tree / metadata / link inventory | `002` | Inspection findings under `assistant/docs/` |
| Embedding model + keyword engine + chunking | `003` | Evaluate against real `framework/` |
| MCP optional feature support in Claude Desktop | `004` | Verify client, don’t assume protocol ≠ support |
| Skill catalogue fields vs framework docs | `005` | Depends on 002 |
| Deliverable schema set / first human formats | `006` | JSON Schema leading canonical |
| OS matrix detail / non-Docker recipe | `007` | Must be first-class |

## Alternatives considered (program level)

### Single mega-feature vs chronological features

- **Chosen**: `001` umbrella + `002`–`007` phases  
- **Rejected**: Only `001` for all delivery — loses chronology and overwhelms Speckit/AWP  
- **Rejected**: Dropping `001` — loses full-context capture of `base.md`

### Speckit implement vs AWP next

- **Chosen**: AWP executes; Speckit stops at plan/tasks for delivery features  
- **Rejected**: Dual executors — conflicting “next task” and commits

## References

- `assistant/base.md` (canonical design)
- `specs/_shared/design-source/base.md`
- `specs/SPECS.md`
- `.specify/memory/constitution.md`

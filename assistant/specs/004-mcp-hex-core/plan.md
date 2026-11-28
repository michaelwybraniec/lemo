# Implementation Plan: Hexagonal Core and MCP

**Branch**: `004-mcp-hex-core` | **Date**: 2026-11-27 | **Spec**: [spec.md](./spec.md)

**Canonical design:** [`../../../base.md`](../../../base.md) (`assistant/base.md`)  
**Program:** [`../001-lemo-full-product/`](../001-lemo-full-product/) · **OQ:** [`../OPEN-QUESTIONS.md`](../OPEN-QUESTIONS.md) · **Chronology:** [`../SPECS.md`](../SPECS.md)  
**Execution:** Speckit defines; AWP ships (`4.1`–`4.4`).  
**Depends on:** `003-rag-grounding` (**shipped**)  
**Design sections:** §10–§12 · **FRs:** FR-029–FR-035, FR-009 · **Clarify:** session 2026-11-27 (5 locks)

## Summary

Relocate Phase 2 RAG into hexagonal `assistant/src/lemo/`, add MCP stdio inbound adapter (`health`, `search_framework`, `explain_topic`), split stores (framework index vs `lemo-app.sqlite`), and keep capability catalogue truthful via live registry (CI + health on drift).

## Technical Context

**Language/Version**: Python 3.11+  
**Primary Dependencies**: MCP Python SDK (stdio); pytest; existing Phase 2 RAG (hashing/MiniLM + FTS); optional sentence-transformers  
**Storage**:  
- Framework: `assistant/data/index/` (vector + FTS/`lemo.sqlite`)  
- App/ops: `assistant/data/lemo-app.sqlite` (`app_meta`)  
**Testing**: pytest; domain-no-MCP import lint; catalogue↔registry assert; MCP Inspector smoke (SC-001)  
**Target Platform**: Local MCP stdio (Inspector required; Claude Desktop optional)  
**Project Type**: Hexagonal modular monolith under `assistant/src/lemo/`  
**Constraints**: assistant-only writes; framework RO; presentation untouched; always abstain; MCP inbound only; tools → use cases only  
**Deferred**: heavy DI framework; optional MCP features; assessment tables (`006`); full diagnostics (`007`)

## Constitution Check

| Gate | Pre-design | Post-design |
|------|------------|-------------|
| Assistant-scoped paths | PASS | PASS — index + `lemo-app.sqlite` under `assistant/data/` |
| Framework/presentation isolation | PASS | PASS — RO fs adapter |
| Framework authority / abstain | PASS | PASS — `explain_topic` → GroundingPort |
| Hexagonal modular monolith | PASS | PASS — `lemo/` + MCP adapter only |
| Speckit define / AWP ship | PASS | PASS — AWP `4.1`–`4.4` |

## Project Structure

### Documentation (this feature)

```text
specs/004-mcp-hex-core/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/mcp-tools-v0.md
├── checklists/requirements.md
├── design-source/
├── spec.md
└── tasks.md
```

### Source / deliverables (at ship)

```text
assistant/src/lemo/
  domain/                 # pure (no mcp / no chroma imports)
  application/            # ingest, search, explain/ground, health
  ports/
  adapters/
    mcp_stdio/            # tools + resources + prompts
    chroma/
    sqlite/               # index FTS + lemo-app.sqlite
    fs_framework/
  cli/                    # thin CLI from 003
  main.py                 # composition root
assistant/data/
  index/                  # framework RAG
  lemo-app.sqlite         # app_meta
assistant/docs/mcp-capability-catalogue.md
assistant/tests/…         # import lint, catalogue match, tool unit tests
```

## Complexity Tracking

None unjustified. Phase 2 code move is intentional (clarify B).

## Approach (post-clarify)

1. Scaffold `assistant/src/lemo/`; **move/wrap** Phase 2 modules; leave shims or delete flat `assistant/src/{application,domain,adapters,cli}` after green tests.
2. Add `lemo-app.sqlite` + `app_meta`; keep framework ingest cursor in index DB.
3. Implement MCP stdio tools/resources/prompts → use cases only; wire composition in `main.py`.
4. Catalogue from live tool registry; CI assert + health `catalogue_match`.
5. Domain-no-MCP lint; MCP Inspector smoke doc; ADR-0002/0003; OPEN-QUESTIONS 10–12.

## Ship gates

- [ ] Domain zero MCP/Chroma imports (lint/test)
- [ ] Tools call use cases only; abstain path works
- [ ] Split stores in place
- [ ] Catalogue ↔ registry match (CI + health)
- [ ] MCP Inspector smoke documented (SC-001)
- [ ] No framework/presentation writes

## Next command

`/speckit-tasks` → align AWP `4.1`–`4.4` → `awp start` on **4.1**.

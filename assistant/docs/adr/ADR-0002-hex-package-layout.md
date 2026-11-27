# ADR-0002: Hexagonal package layout under `lemo/`

**Status:** Accepted  
**Date:** 2026-11-27  
**Speckit:** `004-mcp-hex-core` · AWP **4.4** (layout landed in **4.1**)

## Context

Phase 2 RAG lived under flat `assistant/src/{application,domain,adapters,cli}`. Phase 3 requires a hexagonal core with MCP as an inbound adapter, domain free of MCP/Chroma imports, and composition without a heavy DI framework. Clarify 2026-11-27 locked relocation into `assistant/src/lemo/`.

## Decision

| Concern | Choice |
|---------|--------|
| Package root | `assistant/src/lemo/` |
| Layers | `domain/` · `application/` · `ports/` · `adapters/{mcp_stdio,chroma,sqlite,fs_framework}` · `cli/` · `main.py` |
| DI | Explicit `create_app()` composition root (no DI container) |
| Index store | `assistant/data/index/` (vector + FTS / `lemo.sqlite`) |
| App/ops store | `assistant/data/lemo-app.sqlite` (`app_meta` only in v0) |
| Domain purity | Pytest `tests/architecture/test_domain_imports.py` forbids mcp/chromadb/adapter imports |

## Consequences

- Phase 2 RAG modules moved into `lemo/`; old dual tree removed.
- MCP tools call application use cases only.
- OQ 11.1–11.6 provisionally confirmed by this layout + import lint.

## Alternatives considered

- Keep flat `src/` and add MCP beside it — rejected (clarify: relocate into `lemo/`).
- Full Clean Architecture / heavy DI — rejected (explicit wiring sufficient).

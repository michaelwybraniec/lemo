# Research: Hexagonal Core and MCP (004) — excellent define

**Date**: 2026-11-27 (deepened)  
**Design:** `assistant/base.md` §10–§12 · [`../OPEN-QUESTIONS.md`](../OPEN-QUESTIONS.md)

## Locked

- Hexagonal modular monolith; MCP = inbound adapter only
- Chroma + SQLite; Claude Desktop primary client; disclose Anthropic cloud
- Always abstain; assistant-only paths

## Clarify decisions (2026-11-27)

| Topic | Decision |
|-------|----------|
| Hex vs Phase 2 | **B** — `assistant/src/lemo/`; move/wrap RAG |
| Catalogue | **B** — from live registry |
| Stores | **B** — `data/index/` vs `data/lemo-app.sqlite` |
| SC-001 | **B** — Inspector required; Desktop optional |
| Drift failure | **C** — CI **and** health |

## Package layout (§11) — clarify 2026-11-27 **locked B**

**Decision:** Adopt `assistant/src/lemo/` as the hex root; **move/wrap** Phase 2 RAG (`assistant/src/application|domain|adapters|cli`) into that tree.  
**Rationale:** One package tree; domain stays MCP-free; matches research layout.  
**Alternatives:** Keep flat Phase 2 paths; façade-only `lemo/`; leave RAG as external import.

```text
assistant/src/lemo/
  domain/           # pure types/rules; no MCP/Chroma imports (+ grounding/retrieval models)
  application/      # use cases: ingest, search, explain/ground, health
  ports/            # inbound/outbound interfaces
  adapters/
    mcp_stdio/      # tools/resources/prompts → use cases
    chroma/
    sqlite/         # FTS + app_meta (+ Phase 2 index store)
    fs_framework/   # RO allowlisted reader
  cli/              # thin CLI (from 003) optional under lemo
  main.py           # composition root / DI
```

DI: simple explicit composition in `main.py` (no heavy framework) unless complexity forces later.

## MCP surface v0 (§10.1–10.4)

| Kind | Name | Maps to |
|------|------|---------|
| tool | `health` | HealthReport |
| tool | `search_framework` | RetrievalPort.search |
| tool | `explain_topic` | GroundingPort.ground (+ optional search) |
| resource | `lemo://health` | same as health |
| resource | `lemo://docs/capability-catalogue` | generate/validate from live registry; mismatch fails **CI + health** (clarify B+C) |
| prompt | `situation_to_scope` | UX default from `docs/product-ux.md` |

Later phases **extend** tools (catalogue browse, skills, deliverables) — do not invent them here beyond stubs/refusals.

## Client compatibility (§10.5, 10.8)

| Client | Target | Notes |
|--------|--------|-------|
| Claude Desktop | **primary product client** | stdio MCP; optional for SC-001 |
| MCP Inspector | **SC-001 required smoke** (clarify 2026-11-27) | document procedure + result |
| Others | best-effort | document only what tested |

Optional MCP features (sampling, etc.): **off** until needed.

## Stores (§12) — clarify 2026-11-27 **locked B (split)**

**Decision:** Keep framework RAG index separate from app/ops DB.  
- **Framework index root:** `assistant/data/index/` — vector store (`chroma/`) + FTS/`lemo.sqlite` (chunk text, embeddings path, `ingest_file` for framework files).  
- **App/ops DB:** `assistant/data/lemo-app.sqlite` — `app_meta(key,value)` now; later non-framework tables (`006`/`007`).  

**Rationale:** Vector/knowledge store for framework vs structured app state; clearer backup and retention.  
**Alternatives:** Single combined `lemo.sqlite` (refined A); fully separate index.sqlite + app.sqlite under `data/sqlite/`.

Assessment/plan tables arrive with `006`. Retention defaults deferred to `007`.

## ADR at ship

`ADR-0002-hex-package-layout.md`, `ADR-0003-mcp-tool-v0.md`


## Compatibility matrix (provisional)

| Client | Transport | Target | Notes |
|--------|-----------|--------|-------|
| Claude Desktop | stdio | primary | Document version tested |
| MCP Inspector | stdio | required smoke | Dev verify |
| Other MCP hosts | stdio | best-effort | Only claim what was tested |

## DI / composition

Prefer explicit wiring in `main.py` over a heavy DI framework until module count justifies it (open Q 11.4). Record choice in ADR-0002 at ship.

## SQLite growth path

| Phase | DB | Tables |
|-------|-----|--------|
| 003/004 | `data/index/lemo.sqlite` | framework ingest_file, chunks/FTS |
| 004 | `data/lemo-app.sqlite` | app_meta |
| 006 | `lemo-app.sqlite` | deliverable_record (optional) |
| 007 | `lemo-app.sqlite` | eval_run (optional) |

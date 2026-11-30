# Lemo architecture

**Global view** of the modular monolith. Critical systems have their own pages below.  
Decisions: [`../adr/`](../adr/) · Design: [`../../base.md`](../../base.md) §11 · Layout: [ADR-0002](../adr/ADR-0002-hex-package-layout.md).

## Context

```mermaid
flowchart LR
  User([Engineer / EM])
  Desktop[Claude Desktop / MCP client]
  Lemo[Lemo modular monolith<br/>assistant/src/lemo]
  FW[(framework/ Markdown<br/>read-only)]
  Data[(assistant/data<br/>index + app sqlite + JSON)]
  Out[(assistant/outputs)]

  User --> Desktop
  Desktop -->|stdio MCP| Lemo
  User -->|CLI| Lemo
  Lemo -->|read| FW
  Lemo --> Data
  Lemo --> Out
```

- **In scope:** everything under `assistant/`
- **Out of scope:** writes to `framework/` or `presentation/`; maintaining external PM/backlog systems
- **Cloud:** Anthropic inference may see prompts + retrieved passages; local stores stay local ([`../security.md`](../security.md))

## Hexagonal modular monolith

```mermaid
flowchart TB
  subgraph inbound [Inbound adapters]
    MCP[mcp_stdio]
    HTTP[http_local Client]
    CLI[cli]
  end
  subgraph app [Application use cases]
    UC[retrieval · grounding · catalogue · skills<br/>capabilities · deliverables · health · diagnostics · updates<br/>conversation]
  end
  subgraph domain [Domain]
    DOM[concepts · policies · models]
  end
  subgraph outbound [Outbound adapters]
    CH[chroma / FTS]
    SQL[sqlite]
    FS[fs_framework · catalogue_json · capabilities_json · outputs_fs]
  end

  MCP --> UC
  CLI --> UC
  UC --> DOM
  UC --> outbound
```

| Layer | Path | Rule |
|-------|------|------|
| Composition root | `lemo/main.py` → `create_app()` | Explicit wiring; no DI container |
| Inbound | `adapters/mcp_stdio`, `cli/` | Call use cases only |
| Application | `application/*` | Orchestration |
| Domain | `domain/*` | No MCP / Chroma / adapter imports (linted) |
| Ports | `ports/` + `application/*/ports.py` | Interfaces |
| Outbound | `adapters/*` | Chroma, SQLite, FS, JSON stores |

## Package map

```text
assistant/src/lemo/
  main.py                 # create_app()
  domain/                 # grounding, catalogue, capabilities, deliverables, retrieval, health, ops
  application/            # use cases + services
  ports/                  # shared port types
  adapters/
    mcp_stdio/            # inbound MCP
    chroma/  sqlite/  fs_framework/
    catalogue_json/  capabilities_json/  outputs_fs/
  cli/                    # lemo-rag, lemo-catalogue, …
```

## Critical systems

```mermaid
flowchart LR
  MCP[MCP] --> RAG[Retrieval / grounding]
  MCP --> Cat[Catalogue / skills]
  MCP --> Cap[Capabilities / deliverables]
  MCP --> Ops[Health / diagnostics / updates]
  RAG --> Store[(Index + framework RO)]
  Cat --> JSON[(data JSON)]
  Cap --> Out[(outputs + INDEX)]
  Ops --> AppDB[(app sqlite)]
```

| System | Doc | ADR / docs |
|--------|-----|------------|
| Retrieval & grounding | [`retrieval.md`](./retrieval.md) | ADR-0001 · eval |
| MCP surface | [`mcp.md`](./mcp.md) | ADR-0003 · catalogue |
| Client surface | [`client.md`](./client.md) | ADR-0007 · Speckit 010 |
| Catalogue & skills | [`catalogue-skills.md`](./catalogue-skills.md) | ADR-0004 |
| Capabilities & deliverables | [`capabilities-deliverables.md`](./capabilities-deliverables.md) | ADR-0005 |
| Persistence & paths | [`persistence.md`](./persistence.md) | ADR-0002 |
| Ops, updates & security | [`ops-security.md`](./ops-security.md) | ADR-0006 |

## Runtime topologies

| Mode | Entry | Notes |
|------|-------|--------|
| MCP stdio | `lemo-mcp` | Primary Desktop / Inspector path |
| Native CLI | `lemo-rag`, `lemo-catalogue`, … | Same `create_app()` services |
| Docker Compose | `assistant/docker/` | Preferred install; mounts data/outputs rw, framework ro |

See [`../install.md`](../install.md).

## Non-negotiables

1. Framework-only answers for framework claims; otherwise abstain / gap.
2. MCP tools → application use cases → ports/adapters (never DB from handlers).
3. No writes outside `assistant/` (configured data/outputs).
4. Catalogue lists **implemented** tools only.
5. Split to microservices only with evidence ([base.md](../../base.md) §11.6) — not v1.

# Critical system: MCP surface

**Owns:** stdio transport, tool/resource/prompt registry, Desktop/Inspector access.  
**Code:** `adapters/mcp_stdio/` (`server`, `tools`, `catalogue`, `prompts`)  
**ADR:** [ADR-0003](../adr/ADR-0003-mcp-tool-v0.md) · Live catalogue: [`../mcp-capability-catalogue.md`](../mcp-capability-catalogue.md)

## Role

MCP is an **inbound adapter**, not the core. Handlers (`McpToolHandlers`) delegate to application services from `create_app()`.

```mermaid
flowchart LR
  Client[Claude Desktop / Inspector]
  Server[mcp_stdio.server]
  Tools[McpToolHandlers]
  App[Application services]

  Client -->|stdio| Server --> Tools --> App
```

## Surface (shipped)

| Kind | Examples |
|------|----------|
| Tools | `health`, `search_framework`, `explain_topic`, catalogue/skills/capability/deliverable/diagnostics tools as registered |
| Resources | e.g. `lemo://health`, `lemo://docs/capability-catalogue`, `lemo://outputs/index` |
| Prompts | `situation_to_scope` (no invent-framework instructions) |

Exact names: `TOOL_REGISTRY` / `IMPLEMENTED_TOOLS` in `catalogue.py` — **must match** health `catalogue_match` and docs.

## Branding

Server `Implementation.icons` is set from `assistant/assets/lemo-icon-256.png` as a `data:image/png;base64,…` URI (`lemo.branding.mcp_icons`) so stdio clients (Claude Desktop / Inspector) can show the Lemo mark without an HTTPS fetch. Full logo: `assistant/assets/lemo.png` (README).

## Rules

1. Catalogue = implemented only (CI + health enforce).
2. Confidential deliverables on MCP listings → id/type/sensitivity only ([`../security.md`](../security.md)).
3. Desktop MCP config is **document-only** — installers never write Desktop config.
4. Cloud disclosure on health / docs (Anthropic).
5. MCP icon comes from server initialize metadata — not from `.cursor/mcp.json` / Desktop JSON.

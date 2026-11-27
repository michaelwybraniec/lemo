# MCP capability catalogue (v0)

**Live source of truth**: `lemo.adapters.mcp_stdio.catalogue.TOOL_REGISTRY`  
(must equal `IMPLEMENTED_TOOLS` in `lemo.application.health`).  
Resource URI: `lemo://docs/capability-catalogue` (markdown from `catalogue_markdown()`).

Drift between catalogue/docs and the live registry **fails CI**
(`tests/mcp/test_catalogue_match.py`) and health check `catalogue_match`.

## Cloud disclosure

Claude's model runs in Anthropic's cloud; prompts and retrieved passages may
be sent to Anthropic even when the MCP server, framework files, databases, and
generated outputs remain local. Local MCP does **not** imply fully local
inference. Local LLM is not required for v1 (OQ 15.6).

## Implemented tools (v0)

| Tool | Purpose |
|------|---------|
| `health` | HealthReport: status, stores, `catalogue_ok`, cloud disclosure |
| `search_framework` | Hybrid RRF search; empty index → degraded / `index_empty` |
| `explain_topic` | Grounded explain; `covered` / `partial` / `abstain` |

## Resources

| URI | Status |
|-----|--------|
| `lemo://health` | HealthReport JSON |
| `lemo://docs/capability-catalogue` | Markdown from live registry |

## Prompts

| Name | Status |
|------|--------|
| `situation_to_scope` | Implemented — must not invent framework content |

## MCP Inspector / stdio smoke (SC-001)

**Required** for Speckit SC-001. Claude Desktop optional.

### Procedure (human GUI Inspector)

```bash
cd assistant
npx @modelcontextprotocol/inspector \
  .venv/bin/python -m lemo.adapters.mcp_stdio.server
```

Or console script: `lemo-mcp` (with `PYTHONPATH=src` / editable install).

### Results (2026-11-27) — protocol smoke

Agent environment used the **official MCP Python SDK `ClientSession` over stdio**
(same protocol surface as MCP Inspector; GUI Inspector not automated here).

| Field | Value |
|-------|-------|
| Client | MCP Python SDK `ClientSession` (stdio; Inspector-equivalent protocol) |
| Client version | mcp `2.3.0` |
| Protocol | `2025-11-25` |
| Server | `lemo` `0.2.0` |
| Date | 2026-11-27 |
| `health` | `status=degraded` (empty default index OK); `cloud_disclosure` present; `catalogue_ok=true` |
| `search_framework` | empty index → `degraded` / `index_empty` |
| `explain_topic` abstain | `status=abstain` on general-advice query |
| Catalogue resource | lists only the three implemented tools |
| Claude Desktop (optional) | _not tested_ |

GUI MCP Inspector: run the procedure above locally to confirm UI parity; record
client version if different from SDK smoke.

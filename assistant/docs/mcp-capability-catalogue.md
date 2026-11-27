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

## MCP Inspector smoke (SC-001)

**Required** for Speckit SC-001. Claude Desktop optional.

### Procedure

1. From `assistant/`: ensure index exists (`lemo-rag ingest` if needed) and
   deps installed (`.venv` with `mcp`).
2. Launch Inspector against stdio:

   ```bash
   npx @modelcontextprotocol/inspector \
     .venv/bin/python -m lemo.adapters.mcp_stdio.server
   ```

   Or console script: `lemo-mcp`.

3. Call `health` → JSON with `cloud_disclosure` and `catalogue_ok`.
4. Read resource `lemo://docs/capability-catalogue` → only the three tools above.
5. Call `search_framework` with a known practice query → hits or degraded empty.
6. Call `explain_topic` with an OOD query → `status: abstain`.

### Results (fill in task 4.4 / T030)

| Field | Value |
|-------|-------|
| Client | MCP Inspector (required) |
| Client version | _TBD_ |
| Date | _TBD_ |
| `health` | _TBD_ |
| `search_framework` | _TBD_ |
| `explain_topic` abstain | _TBD_ |
| Catalogue resource | _TBD_ |
| Claude Desktop (optional) | _not tested_ |

# MCP capability catalogue (v0)

**Source of truth for implemented tools**: live MCP tool registry in
`lemo.adapters.mcp_stdio` (see also `IMPLEMENTED_TOOLS` in
`lemo.application.health`). Catalogue drift must fail CI and health
`catalogue_match` (Phase 3 card 4.3).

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

## Resources (planned / partial)

| URI | Status |
|-----|--------|
| `lemo://health` | Via `health` tool (resource wire-up in 4.3) |
| `lemo://docs/capability-catalogue` | Generated from live registry in 4.3 |

## Prompts

| Name | Status |
|------|--------|
| `situation_to_scope` | 4.3 |

## MCP Inspector smoke (SC-001)

**Required** for Speckit SC-001. Claude Desktop optional.

### Procedure (stub — fill results in 4.4)

1. From `assistant/`: ensure index exists (`lemo-rag ingest` if needed) and
   deps installed (`.venv` with `mcp`).
2. Launch Inspector against stdio:

   ```bash
   # Example — adjust to your Inspector install
   npx @modelcontextprotocol/inspector \
     .venv/bin/python -m lemo.adapters.mcp_stdio.server
   ```

   Or use console script: `lemo-mcp` (same module).

3. Call `health` → expect JSON with `cloud_disclosure` and `status` ok|degraded.
4. Call `search_framework` with a known practice query → hits or degraded empty.
5. Call `explain_topic` with an OOD query → `status: abstain`.

### Results (fill in task 4.4 / T030)

| Field | Value |
|-------|-------|
| Client | MCP Inspector (required) |
| Client version | _TBD_ |
| Date | _TBD_ |
| `health` | _TBD_ |
| `search_framework` | _TBD_ |
| `explain_topic` abstain | _TBD_ |
| Claude Desktop (optional) | _not tested_ |

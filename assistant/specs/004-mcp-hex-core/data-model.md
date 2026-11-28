# Data Model: Hex / MCP / SQLite (004) — excellent

## Package map

```text
assistant/src/lemo/          # clarify: relocate/wrap Phase 2 RAG here
  domain/           # Query, Claim, GroundingStatus, HealthStatus — pure
  application/      # ingest, search, explain/ground, GetHealth
  ports/            # inbound/outbound Protocol/ABC
  adapters/
    mcp_stdio/
    chroma/
    sqlite/         # index FTS + lemo-app.sqlite adapters
    fs_framework/
  cli/
  main.py
```

## Domain types

| Type | Fields |
|------|--------|
| FrameworkQuery | text, filters? |
| Claim | text, kind, source_chunk_ids |
| GroundingStatus | covered\|partial\|abstain |
| HealthStatus | ok\|degraded\|error |
| HealthCheck | name, status, detail? |

## HealthReport

| Field | Type | Required | Notes |
|-------|------|----------|-------|
| status | HealthStatus | yes | Aggregate |
| app_version | string | yes | |
| framework_path | string | yes | |
| framework_reachable | bool | yes | |
| chroma_ok | bool | yes | framework vector index |
| sqlite_ok | bool | yes | `lemo-app.sqlite` reachable |
| index_ok | bool | no | `data/index/` healthy |
| catalogue_ok | bool | yes | catalogue == live tool registry |
| index_chunk_count | int | no | |
| local_mod_visible | bool | yes | false until `007` wires detector |
| cloud_disclosure | string | yes | Anthropic cloud notice |
| checks | HealthCheck[] | yes | must include `catalogue_match` |
| generated_at | string | yes | ISO-8601 |

## Stores (clarify 2026-11-27)

| Store | Path | Holds |
|-------|------|-------|
| Framework index | `assistant/data/index/` | Vector (`chroma/`) + FTS/`lemo.sqlite` + framework `ingest_file` |
| App/ops DB | `assistant/data/lemo-app.sqlite` | `app_meta`; later non-framework tables |

## App SQLite v0 DDL (`lemo-app.sqlite`)

```sql
CREATE TABLE IF NOT EXISTS app_meta (
  key TEXT PRIMARY KEY,
  value TEXT NOT NULL
);
```

Framework `ingest_file` remains in the **index** DB (Phase 2), not duplicated in `lemo-app.sqlite` unless a sync view is added later.

## MCP tool args / results

| Tool | Args | Result |
|------|------|--------|
| `health` | `{}` | HealthReport JSON |
| `search_framework` | `{query, top_k?, path_prefix?}` | `{hits: RetrievalHit[]}` |
| `explain_topic` | `{query}` | GroundingResult JSON |

## Resources

| URI | Body |
|-----|------|
| `lemo://health` | HealthReport |
| `lemo://docs/capability-catalogue` | Markdown listing implemented tools only |

## Prompts

| Name | Purpose |
|------|---------|
| `situation_to_scope` | NL situation → propose framework scope (from `docs/product-ux.md`) |

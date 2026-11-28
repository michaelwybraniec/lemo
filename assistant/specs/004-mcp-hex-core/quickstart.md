# Quickstart: Hex + MCP (004) — excellent

## Goal
stdio MCP: `health`, `search_framework`, `explain_topic`; hex under `assistant/src/lemo/`; Phase 2 RAG relocated; catalogue matches live tools.

## Stores
| Role | Path |
|------|------|
| Framework index | `assistant/data/index/` |
| App/ops | `assistant/data/lemo-app.sqlite` |

## Layout
```text
assistant/src/lemo/{domain,application,ports,adapters/{mcp_stdio,chroma,sqlite,fs_framework},cli,main.py}
```

## Defaults (clarify)
- Hex root: `lemo/` (move/wrap Phase 2)
- Catalogue: registry-driven; mismatch → CI **and** health fail
- SC-001: **MCP Inspector** required; Desktop optional

## Execute
```text
awp next   # 4.1 → 4.4
```

## Verify
```bash
# domain must not import mcp / chroma SDK
rg -n "mcp|chromadb|MCP" assistant/src/lemo/domain || true
PYTHONPATH=src pytest assistant/tests -q
```
- health JSON: status + `cloud_disclosure` + `catalogue_ok` / `catalogue_match` check
- `explain_topic` abstains out-of-framework / general-advice
- catalogue resource lists only live tool names
- Document Inspector smoke in `docs/mcp-capability-catalogue.md`

## References
[`spec.md`](./spec.md) Clarifications · [`contracts/mcp-tools-v0.md`](./contracts/mcp-tools-v0.md) · AWP `4.1`–`4.4`

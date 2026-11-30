# Lemo Client surface

**ADR:** [ADR-0007](../adr/ADR-0007-lemo-client-surface.md) · **Spec:** `specs/010-lemo-client-surface/`

## Shape

| Piece | Role |
|-------|------|
| `adapters/http_local/` | Localhost-only inbound HTTP (Starlette); `lemo-client` entry |
| `application/conversation/` | Sessions, turns, scope, memory, map, unknowns, journeys, contexts |
| `application/conversation/llm_store.py` | Model/subscriptions profiles + lanes (secrets not listed raw) |
| `client/public/` | Served SPA (multi-pane composition) |

MCP (`lemo-mcp`) remains the agent-host path. Client does **not** spend Cursor allowance via cookie SSO — use Continue-in-Cursor + MCP snippet.

## Rules

- Bind `127.0.0.1` only
- Never write `framework/` or assessed `repo_path`
- Grounding status is authoritative over any LLM lane
- Design: minimal white, border-first (`contracts/design-system.md`)

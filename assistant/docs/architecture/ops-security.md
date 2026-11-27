# Critical system: Ops, updates & security

**Owns:** health, diagnostics, tag-pinned updates, local-mod detection, scrub/redact.  
**Code:** `application/health.py`, `application/diagnostics/`, `application/updates/`, `application/security/`, `domain/ops/`  
**ADR:** [ADR-0006](../adr/ADR-0006-packaging-updates-security.md) · Docs: [`../security.md`](../security.md) · [`../install.md`](../install.md)

## Flow

```mermaid
flowchart TB
  Health[HealthService] --> Diag[DiagnosticsService]
  Updates[UpdateService] --> Diag
  Diag --> Report[DiagnosticReport]
  MCP[MCP health / diagnostics] --> Health
  MCP --> Diag
  Scrub[security.scrub] --> MCP
```

## Responsibilities

| Piece | Role |
|-------|------|
| Health | SQLite / index / framework reachability / catalogue match / cloud disclosure |
| Diagnostics | Full report including content-hash local-mod inventory |
| Updates | Consumer channel = **GitHub release tags only**; pin tag; no silent overwrite |
| Scrub | Strip secrets from logs/diagnostics; redact confidential MCP listings |

## Security defaults

- Secrets via env only.
- Local LLM **not** required; Anthropic cloud disclosed.
- Installers do not write Claude Desktop config (document-only).

## Ship gate

pytest evaluation suite under `assistant/tests/` — packaging / ops changes must keep the gate green.

# Critical system: Persistence & paths

**Owns:** where state lives, allowlists, retention defaults.  
**Code:** `adapters/sqlite/`, `adapters/chroma/`, `adapters/outputs_fs/`, `adapters/*_json/`  
**ADR:** [ADR-0002](../adr/ADR-0002-hex-package-layout.md) · Install: [`../install.md`](../install.md)

## Stores

| Store | Path (default) | Purpose |
|-------|----------------|---------|
| Vector + FTS index | `assistant/data/index/` | RAG chunks / embeddings / keyword |
| App SQLite | `assistant/data/lemo-app.sqlite` | Ops meta (`app_meta`, …) |
| Catalogue / skills / matrix JSON | `assistant/data/…` | Curated structured knowledge |
| Outputs | `assistant/outputs/` + `INDEX.json` | Deliverables (append-only index) |
| Framework | `framework/` (repo sibling / mount) | **Read-only** source Markdown |

## Path rules

```text
✔  Read  framework/
✔  Read/write  assistant/data, assistant/outputs, assistant/logs
✘  Write  framework/, presentation/
```

Docker: framework mounted **ro**; data/outputs/logs **rw** ([`../install.md`](../install.md)).

## Retention

Default: **keep until user deletes** (no silent purge). Updates never silently overwrite local mods (content-hash inventory — see [`ops-security.md`](./ops-security.md)).

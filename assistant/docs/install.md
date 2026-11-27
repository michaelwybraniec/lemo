# Lemo install guide (v1)

**Design:** `assistant/base.md` §14 · Speckit `007-packaging-ops-qa`  
**Runtimes:** Docker/Compose **preferred**; native Python is first-class when Docker is blocked.  
**Inference:** Local LLM is **not required** for v1 (OQ 15.6). Claude’s model runs in Anthropic’s cloud — prompts and retrieved passages may be sent to Anthropic even when the MCP server, framework files, databases, and generated outputs remain local.

## Layout

```text
one-front-framework/
  framework/          # read-only source material (never write from Lemo)
  presentation/       # out of scope
  assistant/          # Lemo code, data, outputs, docker, scripts, docs
```

## Docker (preferred)

Prerequisites: Docker Engine / Desktop with Compose v2.

From `assistant/`:

```bash
docker compose -f docker/compose.yaml config   # validate
docker compose -f docker/compose.yaml build
docker compose -f docker/compose.yaml up       # or run with your MCP launcher
```

Mounts (see `docker/compose.yaml`):

| Host | Container | Mode |
|------|-----------|------|
| `assistant/data` | `/app/data` | rw |
| `assistant/outputs` | `/app/outputs` | rw |
| `assistant/logs` | `/app/logs` | rw |
| `framework/` (repo sibling) | `/framework` | **ro** |

Lemo must never write into `framework/` or `presentation/`.

## Native runtime

See scripts under `assistant/scripts/` (macOS / Linux / Windows) — completed in AWP **7.2**.

## Claude Desktop MCP (document-only)

Installers **do not** write Claude Desktop config. Paste a stdio server entry yourself — snippet finalized in AWP **7.2**.

## OS smoke matrix

Recorded from actual smoke notes in AWP **7.4** (do not invent versions).

## Updates

Consumer framework updates pin **GitHub release tags only** (not branch tips). Local mods are detected via content-hash inventory (AWP **7.3**).

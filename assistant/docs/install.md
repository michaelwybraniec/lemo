# Lemo install guide (v1)

**Design:** `assistant/base.md` §14 · Speckit `007-packaging-ops-qa`  
**Runtimes:** Docker/Compose **preferred**; native Python is first-class when Docker is blocked.  
**Inference:** Local LLM is **not required** for v1 (OQ **15.6**). Claude’s model runs in Anthropic’s cloud — prompts and retrieved passages may be sent to Anthropic even when the MCP server, framework files, databases, and generated outputs remain local.

## Layout

```text
one-front-framework/
  framework/          # read-only source material (never write from Lemo)
  presentation/       # out of scope
  assistant/          # Lemo code, data, outputs, docker, scripts, docs
```

## Docker (preferred)

Prerequisites: Docker Engine / Desktop with Compose v2. On Windows, **WSL2** is preferred for Docker.

From `assistant/`:

```bash
docker compose -f docker/compose.yaml config   # validate
docker compose -f docker/compose.yaml build
docker compose -f docker/compose.yaml up
```

Mounts (see `docker/compose.yaml`):

| Host | Container | Mode |
|------|-----------|------|
| `assistant/data` | `/app/data` | rw |
| `assistant/outputs` | `/app/outputs` | rw |
| `assistant/logs` | `/app/logs` | rw |
| `framework/` (repo sibling) | `/framework` | **ro** |

Lemo must never write into `framework/` or `presentation/`.

### Parity vs native

| Concern | Docker | Native |
|---------|--------|--------|
| MCP stdio | Container process / launcher | `lemo-mcp` on host venv |
| Data / outputs | Host binds under `assistant/` | Same host paths |
| Framework | RO bind mount | RO configured path |
| Claude Desktop | Document-only snippet (below) | Same |

## Native runtime (first-class)

Requires Python **3.11+**.

| OS | Script |
|----|--------|
| macOS | `scripts/install-macos.sh` |
| Linux | `scripts/install-linux.sh` |
| Windows | `scripts/install-windows.ps1` (or WSL2 + Linux script) |

```bash
# macOS / Linux
chmod +x scripts/install-*.sh
./scripts/install-macos.sh    # or install-linux.sh
source .venv/bin/activate
lemo-mcp
```

```powershell
# Windows PowerShell
.\scripts\install-windows.ps1
.\.venv\Scripts\Activate.ps1
lemo-mcp
```

Install scripts print absolute-path MCP JSON and refuse to mutate Claude Desktop / Cursor config (no autoconfig writer — by design).

## Claude Desktop / Cursor MCP (document-only)

**Clarify lock:** Installers and scripts **must not** write or merge client MCP configuration. They **print** a paste-ready snippet; you add it to Desktop / Cursor yourself. There is no `autoconfig` that edits `mcp.json`.

Example stdio server entry (adjust absolute paths):

```json
{
  "mcpServers": {
    "lemo": {
      "command": "/ABSOLUTE/PATH/TO/assistant/.venv/bin/lemo-mcp",
      "args": [],
      "env": {
        "LEMO_FRAMEWORK_PATH": "/ABSOLUTE/PATH/TO/framework"
      }
    }
  }
}
```

On Windows, point `command` at `assistant\.venv\Scripts\lemo-mcp.exe` (or `python -m lemo.adapters.mcp_stdio.server`).

The Lemo mark is advertised by the server itself (`Implementation.icons` from `assistant/assets/lemo-icon-256.png`). You do not set an icon in the Desktop / Cursor MCP JSON snippet.

## Assess a local product repo (008)

`generate_deliverable(type="gap_analysis", …)` accepts optional **`options.repo_path`** — an **absolute** directory to your product checkout. Lemo reads a small allowlist of basenames (README, package manifests, common configs, Dockerfile/compose) at **relative depth 0–2** and cites them under `body.local_evidence`. It never writes into that tree or into `framework/`.

### Gap export fidelity (009)

- **`covered`** = repo-backed findings only (with `local_evidence_paths` when available).
- **`framework_context`** = retrieved framework passages for orientation — not product coverage.
- **Missing Dockerfile/compose ≠ Dimension 12.** Dim 12 is ownership, monitoring, severity, recover — packaging absence is not a Dim 12 gap.
- **Local-only / non-production tools** may mark Dim 12 / Phase 5 as `out_of_scope` under `body.applicability`.
- Framework version comes from `framework/MANIFEST.json` (override via `options.framework_version`).

**Do not** paste only a GitHub URL. Without a usable `repo_path`, Lemo returns `remote_repo_url_without_path` and asks you to clone locally first.

Example (paths absolute on your machine):

```json
{
  "type": "gap_analysis",
  "situation": "Engineering readiness to compete; Phase 1 current state + Dimension 9 where evidenced",
  "options": {
    "repo_path": "/ABSOLUTE/PATH/TO/your-product-checkout"
  }
}
```

Skill tip: `skills_discover` situation phrases like “assess local product codebase” rank `skill-codebase-current-state`.

## OS smoke matrix

| OS | Docker | Native | Notes (2026-11-27) |
|----|--------|--------|--------------------|
| macOS 13+ (arm64 Darwin) | `docker compose -f docker/compose.yaml config` OK | scripts present | Compose config validated on contributor Mac |
| Ubuntu 22.04+/Debian | Compose documented | `install-linux.sh` | Native script parity; Engine smoke when available |
| Windows 10/11 | WSL2 preferred for Docker | `install-windows.ps1` | Prefer WSL2; PowerShell script document-only Desktop |

Exact Docker Desktop / Engine minors: record here only after a real smoke on that host — do not invent.

## Security & updates (pointers)

- Framework RO allowlist; confidential exports redacted on MCP (AWP **7.3**)
- Consumer updates: **GitHub release tags only**; local mods via content-hash inventory (AWP **7.3**)
- Eval ship gate: pytest seeded suite (AWP **7.4**)

## Lemo Client (010)

Localhost multi-pane UI. After `pip install -e '.[client]'`:

```bash
source .venv/bin/activate
lemo-client          # http://127.0.0.1:8787/  ·  /health
```

Binds **127.0.0.1 only**. **MCP coexistence:** `lemo-mcp` (stdio for Cursor/Claude Desktop) stays the agent-host path. Client Settings → Model / subscriptions supports Cursor handoff + MCP snippet, API BYOK, and local profiles — **no** cookie SSO to spend Cursor allowance inside the Client.

## Verify after install

```bash
# Health / tools via your MCP client, or:
source .venv/bin/activate
python -c "from lemo.main import create_app; a=create_app(); print(a.health.report().status); a.retrieval.close(); a.app_db.close()"
```

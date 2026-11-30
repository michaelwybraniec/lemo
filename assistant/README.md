# Lemo

<p align="center">
  <img src="./assets/lemo.png" alt="Lemo logo" width="220" />
</p>

A comprehensive local **Engineering Management and Operations Assistant** for Human-Agentic teams in 2027.

Use it with your agent (Claude Desktop, Cursor, MCP Inspector, …). After install, run:

```bash
lemo-mcp
```

Point your MCP client at that command (stdio). Snippet: [`docs/install.md`](./docs/install.md).

**Lemo Client** (localhost workspace UI — Speckit `010`):

```bash
pip install -e '.[client]'
lemo-client   # http://127.0.0.1:8787/
```

Client and MCP coexist. Cursor allowance is spent in Cursor via MCP / Continue-in-Cursor — not via Client cookie login. Details: [`docs/architecture/client.md`](./docs/architecture/client.md), [`client/README.md`](./client/README.md).

Brand mark: [`assets/lemo.png`](./assets/lemo.png) — swap that file to update README + (after regenerating the 256px icon) MCP; see [`assets/README.md`](./assets/README.md).

[![License](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](./LICENSE)
[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![MCP](https://img.shields.io/badge/MCP-stdio-000000?logo=anthropic&logoColor=white)](https://modelcontextprotocol.io/)
[![ChromaDB](https://img.shields.io/badge/ChromaDB-vector-FF6F61)](https://www.trychroma.com/)
[![SQLite](https://img.shields.io/badge/SQLite-local_store-003B57?logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?logo=docker&logoColor=white)](./docs/install.md)
[![JSON Schema](https://img.shields.io/badge/JSON_Schema-deliverables-000000?logo=json&logoColor=white)](./schemas/)
[![pytest](https://img.shields.io/badge/pytest-eval_gate-0A9EDC?logo=pytest&logoColor=white)](./docs/evaluation/)

## Quick start

```bash
cd assistant
./scripts/install-macos.sh    # or install-linux.sh / install-windows.ps1
source .venv/bin/activate
lemo-mcp
```

Install scripts set up the venv and **print** a ready-to-paste MCP JSON snippet (absolute paths). They do **not** write Claude Desktop / Cursor config — paste it yourself ([`docs/install.md`](./docs/install.md)).

To assess a product codebase, pass absolute `options.repo_path` into `generate_deliverable` (`gap_analysis`). Bare GitHub URLs alone are refused. Evidence depth, covered vs framework context, and Dim 12 mapping: [`docs/install.md`](./docs/install.md#assess-a-local-product-repo-008) (009 fidelity).

## License

Lemo code and docs under `assistant/` are **Apache License 2.0** — see [`LICENSE`](./LICENSE) and [`NOTICE`](./NOTICE).  
`framework/` and `presentation/` are **not** covered; Lemo may read the framework, not redistribute it under this license.

## Contributing

Contributions are welcome via **GitHub flow** (issue → branch → PR → review).  
See [`CONTRIBUTING.md`](./CONTRIBUTING.md): Apache-2.0 on contributions, `assistant/`-only by default, `framework/` / `presentation/` read-only.

## Architecture

Hexagonal modular monolith under `assistant/src/lemo/`. Full write-ups: [`docs/architecture/`](./docs/architecture/).

### Context

```mermaid
flowchart LR
  User([Engineer / EM])
  Desktop[Claude Desktop / MCP client]
  Lemo[Lemo modular monolith]
  FW[(framework/ Markdown<br/>read-only)]
  Data[(assistant/data)]
  Out[(assistant/outputs)]

  User --> Desktop
  Desktop -->|stdio MCP| Lemo
  User -->|CLI| Lemo
  Lemo -->|read| FW
  Lemo --> Data
  Lemo --> Out
```

### Hex layers

```mermaid
flowchart TB
  subgraph inbound [Inbound adapters]
    MCP[mcp_stdio]
    CLI[cli]
  end
  subgraph app [Application use cases]
    UC[retrieval · grounding · catalogue · skills<br/>capabilities · deliverables · health · diagnostics · updates]
  end
  subgraph domain [Domain]
    DOM[concepts · policies · models]
  end
  subgraph outbound [Outbound adapters]
    CH[chroma / FTS]
    SQL[sqlite]
    FS[fs_framework · JSON stores · outputs_fs]
  end

  MCP --> UC
  CLI --> UC
  UC --> DOM
  UC --> outbound
```

### Critical systems

```mermaid
flowchart LR
  MCP[MCP] --> RAG[Retrieval / grounding]
  MCP --> Cat[Catalogue / skills]
  MCP --> Cap[Capabilities / deliverables]
  MCP --> Ops[Health / diagnostics / updates]
  RAG --> Store[(Index + framework RO)]
  Cat --> JSON[(data JSON)]
  Cap --> Out[(outputs + INDEX)]
  Ops --> AppDB[(app sqlite)]
```

| System | Detail |
|--------|--------|
| Retrieval & grounding | [`docs/architecture/retrieval.md`](./docs/architecture/retrieval.md) |
| MCP surface | [`docs/architecture/mcp.md`](./docs/architecture/mcp.md) |
| Client surface | [`docs/architecture/client.md`](./docs/architecture/client.md) |
| Catalogue & skills | [`docs/architecture/catalogue-skills.md`](./docs/architecture/catalogue-skills.md) |
| Capabilities & deliverables | [`docs/architecture/capabilities-deliverables.md`](./docs/architecture/capabilities-deliverables.md) |
| Persistence & paths | [`docs/architecture/persistence.md`](./docs/architecture/persistence.md) |
| Ops & security | [`docs/architecture/ops-security.md`](./docs/architecture/ops-security.md) |

## Status (2026-11-27)

Speckit defines **`001`–`007`** graded Excellent; AWP ship **Phases 1–6** (`2.0`–`7.0`) **complete**.  
`.specify/feature.json` → `specs/007-packaging-ops-qa` · mode `007-shipped` · `next_awp_task: null`.

| Track | Where |
|-------|--------|
| Chronology | [`specs/SPECS.md`](./specs/SPECS.md) |
| Coverage | [`specs/BASE-COVERAGE.md`](./specs/BASE-COVERAGE.md) |
| Open questions | [`specs/OPEN-QUESTIONS.md`](./specs/OPEN-QUESTIONS.md) |
| Living docs | [`docs/`](./docs/) · [`docs/install.md`](./docs/install.md) · [`docs/security.md`](./docs/security.md) |
| Architecture | [`docs/architecture/`](./docs/architecture/) (global + critical systems) |
| Schemas | [`schemas/`](./schemas/) |
| ADRs | [`docs/adr/`](./docs/adr/) |

## Design source (always reference this)

- [`base.md`](./base.md) — **canonical** design discussion, decisions, open questions, and delivery guardrails (section 22).
- Speckit: [`specs/_shared/design-source/base.md`](./specs/_shared/design-source/base.md) (keep synced with `base.md`).
- AWP also has `agentic-sdlc/backlog-lemo/pro/base.md` — that is the **AWP agreement**, not a replacement for this file. Prefer `assistant/base.md` when resolving design intent.

## Speckit + AWP (no dual-execute)

**Speckit defines. AWP ships.** Do not run both as parallel executors.

| Step | Tool | Does |
|------|------|------|
| Design | `base.md` | Intent, decisions, open questions — do not shorten away |
| Specify / plan / Speckit tasks | **Speckit skills** | `/speckit-plan` → `/speckit-tasks` (and clarify/analyze/checklist). Each `tasks.md` **maps Speckit T-ids → AWP cards** |
| Day-to-day build + commits | **AWP** | `awp next` ships those cards (Kanban + one commit). AWP cards also **cite** Speckit T-ids |
| Refine | AWP refine | Keep AWP backlog aligned to Speckit maps — **does not** shrink `base.md` |

**Bidirectional link:** Speckit `tasks.md` lists which AWP card ships each T-id; AWP `task-*.md` lists which Speckit T-ids it implements.

**Do not** run Speckit `/speckit-implement` and `awp next` on the same workstream. Ship with AWP; use Speckit skills when defines change.

## Speckit

Speckit is initialized in this directory (`.specify/`).

- Constitution: `.specify/memory/constitution.md`
- Skills live in `assistant/.cursor/skills/` and are symlinked from the monorepo root `.cursor/skills/` so Cursor can discover them while the workspace root stays the monorepo.
- Run Speckit skills with this folder as the Speckit project root (or set `SPECIFY_FEATURE_DIRECTORY` to the active feature under `assistant/specs/`).

Feature chronology (full `base.md` preserved): [`specs/SPECS.md`](./specs/SPECS.md) · [`specs/BASE-COVERAGE.md`](./specs/BASE-COVERAGE.md) · [`specs/OPEN-QUESTIONS.md`](./specs/OPEN-QUESTIONS.md) · [`docs/`](./docs/) · [`schemas/`](./schemas/).

- `001`–`007` — defines graded **Excellent**; ship via AWP **complete** through Phase 6 / `7.0`
- Constitution v1.1: always abstain · mixed relationships · non-Docker first-class · Speckit defines / AWP ships
- Next work: new Speckit feature + AWP cards (none queued), or evidence-driven OQ / provisional UX confirmation

## AWP

AWP lives under `agentic-sdlc/` (agreement, requirements, tech-specs, backlog `lemo` / `pro`).

- Do **not** overwrite design `base.md`; AWP agreement is `agentic-sdlc/backlog-lemo/pro/base.md`.
- Backlog index: [`agentic-sdlc/backlog-lemo/pro/backlog.md`](./agentic-sdlc/backlog-lemo/pro/backlog.md) — all `1.0`–`7.5` under `tasks/completed/`
- Kanban: `cd agentic-sdlc/kanban && npm run watch` → http://localhost:4173

## Hard boundaries

- All Lemo work under `assistant/`
- `framework/` — read-only
- `presentation/` — untouched

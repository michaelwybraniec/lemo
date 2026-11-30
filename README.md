# Lemo

**Author:** Michael Wybraniec · **Framework:** v2.1 · [CHANGELOG](./CHANGELOG.md)

<p align="center">
  <img src="./assistant/assets/lemo.png" alt="Lemo logo" width="200" />
</p>

A comprehensive **L-ocal E-ngineering M-anagement and O-perations** Assistant for Human-Agentic teams in 2027.

Lemo is a **local MCP server** that searches and explains the Lemo framework, browses a knowledge catalogue, discovers skills, lists capabilities, and generates validated GapAnalysis deliverables — without inventing framework content.

**Lemo is an open-source project.** Code and docs under `assistant/` are [Apache License 2.0](./assistant/LICENSE) — use, study, modify, and contribute via GitHub flow ([`assistant/CONTRIBUTING.md`](./assistant/CONTRIBUTING.md)).

<p align="center">
  <a href="./assistant/LICENSE"><img src="https://img.shields.io/badge/License-Apache_2.0-blue.svg" alt="License Apache 2.0" /></a>
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3.11+-3776AB?logo=python&logoColor=white" alt="Python 3.11+" /></a>
  <a href="https://modelcontextprotocol.io/"><img src="https://img.shields.io/badge/MCP-stdio-000000" alt="MCP stdio" /></a>
  <a href="https://www.trychroma.com/"><img src="https://img.shields.io/badge/ChromaDB-vector-FF6F61" alt="ChromaDB" /></a>
  <a href="https://www.sqlite.org/"><img src="https://img.shields.io/badge/SQLite-local_store-003B57?logo=sqlite&logoColor=white" alt="SQLite" /></a>
  <a href="./assistant/docs/install.md"><img src="https://img.shields.io/badge/Docker-Compose-2496ED?logo=docker&logoColor=white" alt="Docker Compose" /></a>
  <a href="./assistant/schemas/"><img src="https://img.shields.io/badge/JSON_Schema-deliverables-000000?logo=json&logoColor=white" alt="JSON Schema" /></a>
  <a href="./assistant/docs/evaluation/"><img src="https://img.shields.io/badge/pytest-eval_gate-0A9EDC?logo=pytest&logoColor=white" alt="pytest" /></a>
  <a href="https://www.markdownguide.org/"><img src="https://img.shields.io/badge/Markdown-framework-000000?logo=markdown&logoColor=white" alt="Markdown" /></a>
</p>

This monorepo = **assistant** (`assistant/`) + **framework** Markdown (`framework/`). Brand mark: [`assistant/assets/lemo.png`](./assistant/assets/lemo.png).  
This root README is the monorepo + framework map; product depth lives in [`assistant/README.md`](./assistant/README.md).

| Path                                                       | What it is                                                                                 |
| ---------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| [`assistant/`](./assistant/)                               | Lemo MCP app, install, architecture, schemas, tests                                        |
| [`framework/`](./framework/)                               | Canonical framework Markdown (Parts, Dimensions, Phases) — **read-only for the assistant** |
| [`scripts/check-manifest.py`](./scripts/check-manifest.py) | Validates `framework/MANIFEST.json` paths                                                  |

**Assess a product checkout:** pass an absolute local `options.repo_path` to `generate_deliverable` (`gap_analysis`). Bare GitHub URLs without a local path are refused (`remote_repo_url_without_path`). Fidelity rules (depth ≤ 2 allowlist, covered vs framework context, Dim 12 mapping): [`assistant/docs/install.md`](./assistant/docs/install.md#assess-a-local-product-repo-008).

## Framework

**Lemo framework** — AI-Native Engineering Management & Operating Framework (author Michael Wybraniec).  
Canonical Markdown: [`framework/`](./framework/). The assistant grounds answers here (read-only). Full TOC: [`framework/README.md`](./framework/README.md).

### Twelve Dimensions

| #   | Dimension                                       | Doc                                                                                                               |
| --- | ----------------------------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| 1   | People, Growth and Performance                  | [`dimensions/01-…`](./framework/part-02-organizational-and-management/dimensions/01-people-growth-performance.md) |
| 2   | Roles, Responsibilities and Collaboration       | [`dimensions/02-…`](./framework/part-02-organizational-and-management/dimensions/02-roles-responsibilities.md)    |
| 3   | Change Management and Organizational Evolution  | [`dimensions/03-…`](./framework/part-02-organizational-and-management/dimensions/03-change-management.md)         |
| 4   | AI Enablement and Adoption                      | [`dimensions/04-…`](./framework/part-02-organizational-and-management/dimensions/04-ai-enablement.md)             |
| 5   | Workflow Transformation and Agentic Engineering | [`dimensions/05-…`](./framework/part-02-organizational-and-management/dimensions/05-workflow-transformation.md)   |
| 6   | Agent Strategy and Governance                   | [`dimensions/06-…`](./framework/part-02-organizational-and-management/dimensions/06-agent-strategy-governance.md) |
| 7   | Architecture and Engineering Platform           | [`dimensions/07-…`](./framework/part-02-organizational-and-management/dimensions/07-architecture-platform.md)     |
| 8   | Engineering Excellence and Delivery             | [`dimensions/08-…`](./framework/part-02-organizational-and-management/dimensions/08-engineering-excellence.md)    |
| 9   | Business Alignment and Strategic Direction      | [`dimensions/09-…`](./framework/part-02-organizational-and-management/dimensions/09-business-alignment.md)        |
| 10  | AI Investment and Cost Management               | [`dimensions/10-…`](./framework/part-02-organizational-and-management/dimensions/10-ai-investment.md)             |
| 11  | Security, Privacy and Responsible AI            | [`dimensions/11-…`](./framework/part-02-organizational-and-management/dimensions/11-security-privacy.md)          |
| 12  | Technical Operations and Service Ownership      | [`dimensions/12-…`](./framework/part-02-organizational-and-management/dimensions/12-technical-operations.md)      |

Index: [`04-twelve-dimensions.md`](./framework/part-02-organizational-and-management/04-twelve-dimensions.md).

### Seven implementation Phases

| Phase | Focus                           | Doc                                                                                                          |
| ----: | ------------------------------- | ------------------------------------------------------------------------------------------------------------ |
|     1 | Understand the current state    | [`phases/01-…`](./framework/part-07-implementation-and-roadmap/phases/01-understand-current-state.md)        |
|     2 | Establish strategic alignment   | [`phases/02-…`](./framework/part-07-implementation-and-roadmap/phases/02-establish-strategic-alignment.md)   |
|     3 | Define engineering standards    | [`phases/03-…`](./framework/part-07-implementation-and-roadmap/phases/03-define-engineering-standards.md)    |
|     4 | Establish agent strategy        | [`phases/04-…`](./framework/part-07-implementation-and-roadmap/phases/04-establish-agent-strategy.md)        |
|     5 | Introduce operational readiness | [`phases/05-…`](./framework/part-07-implementation-and-roadmap/phases/05-introduce-operational-readiness.md) |
|     6 | Measure and improve             | [`phases/06-…`](./framework/part-07-implementation-and-roadmap/phases/06-measure-and-improve.md)             |
|     7 | Continuous evolution            | [`phases/07-…`](./framework/part-07-implementation-and-roadmap/phases/07-continuous-evolution.md)            |

Roadmap: [`13-progressive-implementation.md`](./framework/part-07-implementation-and-roadmap/13-progressive-implementation.md).

### Parts (table of contents)

| Part | Title                                            | Entry                                                                      |
| ---: | ------------------------------------------------ | -------------------------------------------------------------------------- |
|    I | Strategic Foundation                             | [`part-01-…`](./framework/part-01-strategic-foundation/README.md)          |
|   II | Organizational and Management Framework          | [`part-02-…`](./framework/part-02-organizational-and-management/README.md) |
|  III | Engineering Operating Model (incl. Agentic SDLC) | [`part-03-…`](./framework/part-03-engineering-operating-model/README.md)   |
|   IV | AI Agent Strategy                                | [`part-04-…`](./framework/part-04-ai-agent-strategy/README.md)             |
|    V | Incident and Crisis Management                   | [`part-05-…`](./framework/part-05-incident-and-crisis/README.md)           |
|   VI | AI Economics and Productivity                    | [`part-06-…`](./framework/part-06-ai-economics-and-productivity/README.md) |
|  VII | Implementation and Roadmap                       | [`part-07-…`](./framework/part-07-implementation-and-roadmap/README.md)    |
| VIII | Management and Governance                        | [`part-08-…`](./framework/part-08-management-and-governance/README.md)     |
|   IX | External Frameworks and Credits                  | [`part-09-…`](./framework/part-09-external-frameworks/README.md)           |
|    X | Success Criteria                                 | [`part-10-…`](./framework/part-10-success-criteria/README.md)              |
|   XI | Glossary                                         | [`part-11-…`](./framework/part-11-glossary/README.md)                      |
|  XII | Framework Maintenance                            | [`part-12-…`](./framework/part-12-maintenance/README.md)                   |

Also: [templates](./framework/templates/README.md) · [worked Agentic SDLC example](./framework/examples/one-change-through-agentic-sdlc.md) · [role paths 30/60/90](./framework/overview/role-paths.md) · [maturity scorecard](./framework/overview/maturity-scorecard.md).

Machine index: [`framework/MANIFEST.json`](./framework/MANIFEST.json) · check: `python3 scripts/check-manifest.py` ([CI](./.github/workflows/manifest-check.yml)).

### Shape

How it fits: **foundation → how you run → how you adopt → how you govern**.

```mermaid
flowchart TB
  OF(["Lemo framework"])

  subgraph F["1 · Foundation"]
    I["I — Strategic foundation<br/>vision · principles"]
  end

  subgraph C["2 · How the organization runs"]
    II["II — 12 Dimensions<br/>people → ops"]
    III["III — Engineering operating model<br/>alignment · human–AI · Agentic SDLC"]
    IV["IV — AI agent strategy<br/>structure · agent definition"]
  end

  subgraph R["3 · Day-2 & economics"]
    V["V — Incident & crisis"]
    VI["VI — AI economics & productivity"]
  end

  subgraph A["4 · How you adopt it"]
    VII["VII — 7 Implementation Phases<br/>baseline → continuous evolution"]
  end

  subgraph G["5 · Govern & reference"]
    VIII["VIII — Management & governance"]
    IX["IX — External frameworks & credits"]
    X["X — Success criteria"]
    XI["XI — Glossary"]
    XII["XII — Maintenance"]
  end

  OF --> F --> C --> R --> A --> G
  II -.->|measured & rolled out through| VII
  III -.-> VII
  IV -.-> VII
```

Detail: [`framework/overview/framework-map.md`](./framework/overview/framework-map.md) · prose: [`framework/overview/at-a-glance.md`](./framework/overview/at-a-glance.md).

## Credits

Lemo (assistant + framework) is **not a blank-slate invention**. Affiliation or endorsement is **not** implied.

| Category                  | What we use                                                                                                | Names                                                                                  |
| ------------------------- | ---------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------- |
| Architecture & design     | Hexagonal (ports & adapters); DDD; dependency rule; ADRs                                                   | Alistair Cockburn; Eric Evans; Robert Cecil Martin; Michael Nygard                     |
| Delivery (DORA)           | Software delivery performance metrics                                                                      | Nicole Forsgren; Jez Humble; Gene Kim                                                  |
| Productivity (SPACE)      | Multidimensional developer productivity                                                                    | Nicole Forsgren; Margaret-Anne Storey; Chandra Maddila; Thomas Zimmermann; Brian Houck |
| Reliability (SRE)         | SLIs/SLOs, error budgets, incidents, postmortems                                                           | Betsy Beyer; Chris Jones; Jennifer Petoff; Niall Richard Murphy                        |
| Team design               | Team Topologies                                                                                            | Matthew Skelton; Manuel Pais                                                           |
| People & coaching — SBI   | Situation–Behavior–Impact feedback (_Feedback That Works_, 2000; CCL Leadership Development Program roots) | Center for Creative Leadership (CCL); Sloan R. Weitzel; Robert Dorn                    |
| People & coaching — SBIN  | SBI extended with Next Steps (Dimension 1; Part IV §9.4)                                                   | David Daupeyroux                                                                       |
| Product & differentiation | Anti-copy (“never a better shadow”); outcomes / health checks                                              | David Pereira                                                                          |
| Product competency        | Product Competency Wheel (career / AI-native product stack)                                                | Ravi Mehta                                                                             |
| AI risk & governance      | AI RMF (+ GenAI Profile); ISO/IEC 42001 (reference)                                                        | NIST; ISO/IEC                                                                          |
| This framework            | Lemo AI-Native Engineering Management & Operating Framework                                                | Michael Wybraniec                                                                      |
| Lemo runtime & tooling    | MCP stdio tools; local RAG; define/ship workflow                                                           | MCP community; Speckit; AWP                                                            |

Full list: [`foundations-and-credits.md`](./framework/part-09-external-frameworks/foundations-and-credits.md) · [`17-existing-frameworks.md`](./framework/part-09-external-frameworks/17-existing-frameworks.md).

## Quick start

Requires Python **3.11+**.

```bash
cd assistant
./scripts/install-macos.sh    # or install-linux.sh / install-windows.ps1
source .venv/bin/activate
lemo-mcp
```

Paste the printed snippet into Claude Desktop / Cursor MCP config (install scripts do **not** write client config). Details: [`assistant/docs/install.md`](./assistant/docs/install.md).

**Security:** local stores stay under `assistant/`; Claude/Anthropic cloud may still see prompts and retrieved passages — see [`assistant/docs/security.md`](./assistant/docs/security.md).

More: [`assistant/README.md`](./assistant/README.md) · architecture [`assistant/docs/architecture/`](./assistant/docs/architecture/).

## License

- **`assistant/`** (Lemo software & its docs): [Apache-2.0](./assistant/LICENSE) — [`NOTICE`](./assistant/NOTICE)
- **`framework/`**: **not** Apache-2.0. Unless a separate license file is added later, treat as **all rights reserved** (author Michael Wybraniec) — readable by Lemo locally; do not redistribute as if Apache-covered

## Contributing

[`assistant/CONTRIBUTING.md`](./assistant/CONTRIBUTING.md) — GitHub flow; default scope `assistant/` only; `framework/` read-only unless maintainers open that track.

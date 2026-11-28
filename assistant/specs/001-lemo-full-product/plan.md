# Implementation Plan: Lemo Full Product (Program Orchestration)

**Branch**: `001-lemo-full-product` | **Date**: 2026-11-27 | **Spec**: [spec.md](./spec.md)

**Input**: Feature specification from `specs/001-lemo-full-product/spec.md`  
**Canonical design reference:** [`../../../base.md`](../../../base.md) (`assistant/base.md`) — also [design-source/base.md](./design-source/base.md) / [`../_shared/design-source/base.md`](../_shared/design-source/base.md). **Always keep this referenced; do not plan from AWP’s condensed `agentic-sdlc/.../base.md` alone.**  
**Role of this plan**: **Program orchestration only.** It finishes Speckit planning for `001` without implementing the whole product inside this feature. Delivery implementation is sequenced through features `002`–`007` (see [../SPECS.md](../SPECS.md)). Execution cadence is **AWP** (`awp next`); do not dual-execute with Speckit implement.

## Summary

Lemo is the full-product local engineering management and operations assistant grounded in the existing Markdown framework. `001` retains complete design context from `assistant/base.md` (no shortening). This plan:

1. Locks program-level technical context and constitution gates.
2. Maps requirements to chronological Speckit features `002`–`007`.
3. Defines shared structure under `assistant/` for later phases.
4. Does **not** replace phase plans — each of `002`–`007` still runs its own `/speckit-plan`.

## Technical Context

**Language/Version**: Python 3.11+ (application / MCP server)

**Primary Dependencies**: MCP SDK (stdio), Claude Desktop (primary client), local embedding model (chosen in Phase 2 research), ChromaDB, SQLite, Docker/Compose (preferred) + first-class non-Docker runtime

**Storage**: Framework Markdown (source of truth, read-only); ChromaDB (chunks/embeddings/metadata); SQLite (structured operational data); generated outputs under assistant-owned (or configured) dirs outside `framework/` / `presentation/`

**Testing**: pytest; evaluation fixtures for retrieval, grounding, abstention, deliverable validity/regression

**Target Platform**: Local install — Windows, macOS, Linux; Claude Desktop on host; MCP over stdio

**Project Type**: Modular monolith (hexagonal) with MCP inbound adapter — not microservices

**Performance Goals**: Interactive retrieval and grounded answers suitable for desktop conversational use; exact SLOs deferred to phase plans where needed

**Constraints**:
- All Lemo artifacts under `assistant/`
- `framework/` read-only; `presentation/` untouched
- Framework-only authority; **always abstain** outside framework (no general-knowledge mode)
- Speckit defines; AWP ships (no dual-execute)
- Relationships model: **mixed** explicit/implicit; inferred labelled

**Scale/Scope**: Full product (`pro`); phases 1–6 as `002`–`007`; design source complete in `_shared/design-source/base.md`

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Gate | Status |
|------|--------|
| I. Assistant-scoped delivery | PASS — all paths under `assistant/` |
| II. Framework / presentation isolation | PASS — read-only / untouched |
| III. Framework authority and grounding | PASS — FR-016 + always-abstain clarification |
| IV. Hexagonal modular monolith | PASS — deferred detail to `004` but locked here |
| V. Production quality; Speckit+AWP linked | PASS — Speckit define / AWP ship rule documented |
| No dual-execute | PASS — this plan forbids Speckit implement as parallel executor for program delivery |

**Post-design re-check**: PASS — artifacts below are orchestration/docs only under `specs/001-…` and `assistant/`; no writes to `framework/` or `presentation/`.

## Project Structure

### Documentation (this feature)

```text
specs/001-lemo-full-product/
├── plan.md              # This file
├── research.md          # Phase 0 — program decisions & pointers
├── data-model.md        # Phase 1 — shared domain entities
├── quickstart.md        # Phase 1 — how to run the program sequence
├── contracts/           # Phase 1 — program orchestration contract
│   └── program-orchestration.md
├── checklists/
├── design-source/       # → shared full base.md
├── spec.md
└── tasks.md             # From /speckit-tasks (orchestration tasks only)
```

### Source Code (repository — target layout for later phases)

```text
assistant/
├── base.md
├── README.md
├── .specify/
├── specs/                    # 001 umbrella + 002–007 phase features
├── agentic-sdlc/             # AWP backlog lemo/pro
├── src/                      # Created from Phase 3 (004) onward
│   ├── domain/
│   ├── application/
│   ├── adapters/
│   │   ├── inbound_mcp/
│   │   └── outbound_*/
│   └── main_mcp.py
├── tests/
├── schemas/                  # Deliverable JSON Schemas (Phase 5)
├── config/
├── docker/
├── scripts/
└── docs/                     # Phase 1 inspection findings, etc.
```

**Structure Decision**: Single modular-monolith tree under `assistant/src` with hexagonal layers. No monorepo-root app package. Phase features add code only under `assistant/`.

## Complexity Tracking

> No constitution violations requiring justification.

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| — | — | — |

## Program delivery map (chronology)

| Order | Feature | Phase | Plan when | Execute via |
|------:|---------|------:|-----------|-------------|
| 1 | `002-framework-inspection` | 1 | `/speckit-plan` on 002 | AWP tasks citing 002 |
| 2 | `003-rag-grounding` | 2 | after 002 | AWP |
| 3 | `004-mcp-hex-core` | 3 | after 003 | AWP |
| 4 | `005-catalogue-skills` | 4 | after 004 (+ 002 findings) | AWP |
| 5 | `006-capabilities-deliverables` | 5 | after 005 | AWP |
| 6 | `007-packaging-ops-qa` | 6 | after 006 | AWP |

**001 does not implement application code.** Finishing 001 means: program spec + this plan + research/data-model/quickstart/contracts + orchestration `tasks.md`.

## AWP linkage

- Backlog: `agentic-sdlc/backlog-lemo/pro/`
- Refine AWP tasks to cite Speckit feature IDs `002`–`007`
- Day-to-day: `awp next` only for commits
- Do not run `/speckit-implement` in parallel on the same workstream

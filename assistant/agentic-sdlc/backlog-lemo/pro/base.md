# Base: AWP Project Foundation Agreement

**Backlog Name:** lemo
**Project Type:** PRO

## Design source references (do not drop)

| Role | Path |
|------|------|
| **Canonical design** (discussion, decisions, open questions, guardrails) | [`../../../base.md`](../../../base.md) ≡ `assistant/base.md` |
| Speckit shared copy | [`../../../specs/_shared/design-source/base.md`](../../../specs/_shared/design-source/base.md) |
| Speckit program (001) | [`../../../specs/001-lemo-full-product/`](../../../specs/001-lemo-full-product/) |
| Speckit chronology | [`../../../specs/SPECS.md`](../../../specs/SPECS.md) |
| base.md coverage map | [`../../../specs/BASE-COVERAGE.md`](../../../specs/BASE-COVERAGE.md) |
| This file | AWP agreement only — **not** a replacement for `assistant/base.md` |
| `user.md` | Snapshot of design input at AWP init — prefer live `assistant/base.md` for current decisions |

**Authority:** On design intent, `assistant/base.md` wins over this AWP `base.md` and over condensed requirements below.

## 1. Core Objectives (User Provided)

1. Deliver Lemo: a local-first engineering management and operations assistant grounded in the existing Markdown framework
2. Expose capabilities via a local MCP server to Claude Desktop over stdio
3. Support knowledge access and framework application (search, explain, assess, gap analysis, recommendations, deliverables) with framework-only grounding
4. Ship production-quality modular-monolith hexagonal architecture with hybrid RAG (ChromaDB) and SQLite for operational data
5. Keep all Lemo artifacts under assistant/; never modify framework/ or presentation/

## 2. Target Users

1. Software engineers and QA
2. Technical leads and engineering managers
3. Product and organisational stakeholders
4. CEOs and executives needing framework-grounded overviews
5. Other AI agents consuming MCP tools/resources and exported deliverables

## 3. Functional Requirements

1. Natural-language situation intake without mandatory job-title selection
2. Hybrid metadata-aware hierarchical retrieval over framework Markdown
3. Framework-grounded answers with abstention when not covered
4. Framework knowledge catalogue and skills discovery
5. MCP tools, resources, and prompts for search, retrieve, explain, assess, gap analysis, recommendations, deliverables, health
6. Structured deliverables with JSON schemas plus Markdown/Mermaid human renderings
7. Local diagnostics and health checks
8. Docker/Compose packaging with host-persisted data and outputs
9. Detection of official vs locally modified framework content

## 4. Non-Functional Requirements

1. Production quality from the outset (AWP pro)
2. Least-privilege filesystem allowlists; framework read-only by default
3. No public HTTP endpoint required for primary MCP path
4. Windows, macOS, and Linux support
5. Clear disclosure that Claude model processing may leave the machine
6. QA covering retrieval, grounding, abstention, deliverable validity, and regression
7. Speckit and AWP linked; one-task one-commit AWP cadence

## 5. Out of Scope

1. Modifying or reorganising framework/ Markdown
2. Any changes to presentation/
3. Maintaining external project-management or backlog systems
4. Public hosting of the MCP server as the primary design
5. Inventing framework guidance not supported by source evidence
6. Placing .specify/, agentic-sdlc/, or specs/ at monorepo root

## 6. Key Technologies

1. Python
2. MCP (stdio)
3. Claude Desktop
4. ChromaDB
5. SQLite
6. local embeddings
7. Docker/Compose
8. JSON Schema
9. Markdown
10. Mermaid
11. Speckit
12. AWP

## 7. Architecture Approach

Hexagonal architecture (ports and adapters) as a modular monolith. Inbound adapter: local Python MCP server. Application use cases orchestrate search, assessment, gap analysis, recommendations, and deliverable generation. Domain holds framework concepts and grounding rules. Outbound adapters: ChromaDB, SQLite, filesystem, embeddings, Mermaid/rendering. MCP must not leak into domain/application types. Speckit owns feature SDD under assistant/; AWP owns backlog under assistant/agentic-sdlc/.

## 8. Data Models

Framework Markdown remains source of truth. ChromaDB stores chunks, embeddings, and retrieval metadata. SQLite stores structured operational records when needed (team/org context, assessments, gap analyses, plans). Deliverables use canonical JSON with documented schemas plus human renderings. Provenance includes framework version/commit and official vs local modification flags.

## 9. Project Phases (PRO)

1. Phase 0: Speckit + AWP init under assistant/; constitution and boundaries
2. Phase 1: Framework inspection; explicit vs implicit relationships
3. Phase 2: Ingest, hybrid RAG, grounding and abstention
4. Phase 3: Hexagonal core, MCP adapter, health
5. Phase 4: Knowledge catalogue and skills discovery
6. Phase 5: Application capabilities and deliverables
7. Phase 6: Packaging, security, diagnostics, QA hardening

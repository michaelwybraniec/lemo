# Pro Requirements (AWP index)

**Canonical design:** [`../../../base.md`](../../../base.md)  
**Program Speckit:** [`../../../specs/001-lemo-full-product/spec.md`](../../../specs/001-lemo-full-product/spec.md) (full FR-001+ text)  
**Chronology:** [`../../../specs/SPECS.md`](../../../specs/SPECS.md) · **OQs:** [`../../../specs/OPEN-QUESTIONS.md`](../../../specs/OPEN-QUESTIONS.md)  
**Authority:** `assistant/base.md` wins on design intent if this summary conflicts.

## Overview

Lemo is a local engineering management and operations assistant grounded in the existing Markdown framework, exposed via a local MCP server to Claude Desktop (stdio), with framework-only grounding and production-quality hexagonal delivery under `assistant/`.

## Core objectives

1. Framework-grounded knowledge access and application (search, explain, assess, gaps, recommend, deliverables)  
2. Local MCP + Claude Desktop primary client; disclose Anthropic cloud  
3. Hybrid RAG (Chroma) + SQLite operational data  
4. Never modify `framework/` or `presentation/`  

## Target users

Engineers, QA, leads, managers, product/org stakeholders, executives, and other agents (MCP + file exports) — **no mandatory job-title gate** (`docs/product-ux.md`).

## Functional requirements (summary → Speckit FRs)

| Theme | Speckit |
|-------|---------|
| Situation → scope, no role picker | FR-004, FR-005, FR-010 |
| Framework-only + abstain | FR-016–FR-019; 5.5–5.6 resolved |
| Hybrid ingest/retrieval | FR-020–FR-022 |
| Catalogue + skills | FR-014–FR-015, FR-023 |
| Capabilities + deliverables | FR-024–FR-028 |
| MCP hex + health | FR-029–FR-035 |
| Versioning, install, security, diagnostics, QA, docs | FR-036–FR-041 |
| Mixed relationships | FR-014–FR-015; §21 model resolved |
| Non-Docker first-class | FR / clarification Q3 |

## Non-functional

Production quality (AWP `pro`); least privilege; no public MCP endpoint required; Win/macOS/Linux; eval for retrieval/grounding/abstain/deliverables; Speckit define / AWP ship cadence.

## Out of scope

Modifying/reorganising `framework/`; any `presentation/` changes; maintaining external PM/backlogs; inventing framework guidance; Speckit/AWP at monorepo root; general-knowledge mode.

## Success criteria

Phase exits per Speckit SC-001–SC-003 per feature `002`–`007`; program success = grounded usable guidance + honest abstention + local operable MCP without framework pollution.

## Implementation assumptions

- Speckit `001`–`007` defines are authoritative for phase detail  
- Provisional tech defaults in Speckit `research.md` until ADR at ship  
- Phase 1 inspection unblocks catalogue/capability evidence questions  

---
*Index aligned to Speckit + base.md clarity pass (2026-11-27)*

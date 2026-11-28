# Feature Specification: Hexagonal Core and MCP

**Feature Branch**: `004-mcp-hex-core`  
**Status**: **Excellent define** (2026-11-27) — clarifications + plan + tasks ready; ship via AWP `4.1`–`4.4`  
**Chronology**: Delivery Phase **3**

**Design source**: [`design-source/base.md`](./design-source/base.md) · [`research.md`](./research.md) · [`contracts/mcp-tools-v0.md`](./contracts/mcp-tools-v0.md)  
**Program**: [`../001-lemo-full-product/spec.md`](../001-lemo-full-product/spec.md) · **OQ**: [`../OPEN-QUESTIONS.md`](../OPEN-QUESTIONS.md)

## Clarifications

### Session 2026-11-27

- Q: How should the Phase 3 hexagonal layout relate to the Phase 2 code already under `assistant/src/`? → A: **B** — Adopt `assistant/src/lemo/` hex layout; move/wrap Phase 2 RAG into that tree
- Q: How must the capability catalogue stay truthful to live MCP tools? → A: **B** — Catalogue generated or CI-validated from the live MCP tool registry (mismatch = fail)
- Q: Where should Phase 3 SQLite tables (`app_meta`, `ingest_file`) live relative to the Phase 2 index DB? → A: **B** — Split: RAG index stays at `assistant/data/index/` (vector + FTS/`lemo.sqlite`); app/ops DB at `assistant/data/lemo-app.sqlite` for `app_meta` (and later non-framework tables). Framework knowledge ≠ app state.
- Q: What is the minimum smoke evidence required to pass SC-001 for the MCP stdio server? → A: **B** — MCP Inspector smoke required; Claude Desktop optional (document if tested)
- Q: When the capability catalogue drifts from the live tool registry, where must the failure surface? → A: **C** — Both CI/tests and health check on mismatch

## User Scenarios & Testing

### User Story 1 — Hexagonal modular monolith scaffold (P1)

Developer opens `assistant/src/lemo/` with `domain/`, `application/`, `ports/`, `adapters/` and a composition root. Domain has **zero** MCP/Chroma imports. **Phase 2** RAG modules are relocated/wrapped under this tree (clarify 2026-11-27) — no long-lived dual `assistant/src/application` vs `lemo/` trees.

**Acceptance Scenarios**:

1. **Given** the tree, **When** import-lint runs, **Then** `domain/` does not import MCP SDK or adapter modules.
2. **Given** composition root, **When** app starts, **Then** adapters are wired to ports explicitly.

### User Story 2 — MCP stdio tools for search, explain, health (P1)

Claude Desktop (or Inspector) calls `health`, `search_framework`, `explain_topic` over stdio; tools call application use cases only.

**Acceptance Scenarios**:

1. **Given** running server, **When** `health` is called, **Then** structured HealthReport returns (ok|degraded|error).
2. **Given** indexed framework, **When** `search_framework` is called, **Then** hits include provenance fields from `003`.
3. **Given** out-of-framework query, **When** `explain_topic` is called, **Then** grounding abstains (no invented guidance).
4. **Given** empty index, **When** search/explain run, **Then** structured degraded/error — not fabricated content.

### User Story 3 — Capability catalogue reflects reality (P1)

Resource `lemo://docs/capability-catalogue` lists **implemented** tools only; docs under `assistant/docs/` stay aligned. Catalogue is **generated or CI-validated from the live MCP tool registry**; name mismatch fails the check (clarify 2026-11-27).

**Acceptance Scenarios**:

1. **Given** v0 tools, **When** catalogue is read, **Then** it matches live tool names.
2. **Given** later-phase tools not implemented, **When** catalogue is read, **Then** they are absent (not marked available).
3. **Given** catalogue drift vs registry, **When** validation runs, **Then** CI/tests fail **and** health reports `degraded` or `error` for that check.

### Edge Cases

- Client lacks optional MCP features → degrade gracefully; do not assume support (FR-032).
- Framework path missing → health `degraded`/`error` with clear check.
- Concurrent stdio not required; single-client primary path.

## Requirements

### Program FRs

**FR-029–FR-035**, **FR-009**, health subset of **FR-039**, **FR-042**.

### Phase FRs

- **FR-P3-001**: Hexagonal modular monolith under **`assistant/src/lemo/`**; MCP inbound adapter only. Relocate/wrap Phase 2 RAG into this tree (no permanent dual layout).
- **FR-P3-002**: Tools call use cases; no DB access from MCP handlers or domain entities.
- **FR-P3-003**: Split stores (clarify): framework RAG index under **`assistant/data/index/`** (vector + FTS/`lemo.sqlite`, including ingest cursor for framework files); app/ops SQLite at **`assistant/data/lemo-app.sqlite`** for `app_meta` (assessments later in `006`).
- **FR-P3-004**: Framework filesystem adapter is allowlisted read-only.
- **FR-P3-005**: Disclose Anthropic cloud in health/catalogue docs.
- **FR-P3-006**: Domain-no-MCP lint/test MUST exist.

## Success Criteria

- **SC-001**: MCP Inspector stdio smoke **required** and documented; Claude Desktop optional (record version if tested).
- **SC-002**: Import lint proves domain free of MCP types.
- **SC-003**: health/search/explain behave per contracts; abstain path works.
- **SC-004**: Capability catalogue matches live tools (registry-driven generate/validate; mismatch fails **CI and health**).
- **SC-005**: No framework/presentation writes.

## Provisional defaults

Package layout and MCP v0 per [`research.md`](./research.md) / [`data-model.md`](./data-model.md).

## Key Entities

HealthReport, HealthCheck, FrameworkQuery — see [`data-model.md`](./data-model.md). Reuses RetrievalHit / GroundingResult from `003`.

## Dependencies

- **Requires:** `003-rag-grounding` ports available (or stubs that fail closed).
- **Unblocks:** `005` MCP extensions for catalogue/skills.

## Traceability

| base.md | This feature |
|---------|----------------|
| §10 MCP | tools/resources/prompts v0 |
| §11 Hex | package layout + FR-P3-001 |
| §12 stores | SQLite skeleton + Chroma adapter |
| §16 (partial) | health subset |
| FR-009 | cloud disclosure on health/docs |

## Assumptions

- Claude Desktop remains the primary *product* client; **SC-001** closes on MCP Inspector smoke (Desktop optional to document).
- Optional MCP features off until needed (FR-032).
- Assessment/plan SQLite tables deferred to `006`.

## Out of scope

Catalogue browse/skills tools (`005`), deliverable tools (`006`), full diagnostics/Docker (`007`).

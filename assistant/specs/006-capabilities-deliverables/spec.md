# Feature Specification: Capabilities and Deliverables

**Feature Branch**: `006-capabilities-deliverables`  
**Status**: **Excellent define** (2026-11-27) — clarify complete; plan refreshed post-clarify  
**Chronology**: Delivery Phase **5** (depends on `005` **shipped**)

**Design**: [`design-source/base.md`](./design-source/base.md) · [`research.md`](./research.md) · [`contracts/deliverables-jsonschema.md`](./contracts/deliverables-jsonschema.md)  
**Program**: [`../001-lemo-full-product/spec.md`](../001-lemo-full-product/spec.md)

## Clarifications

### Session 2026-11-27

- Q: For Speckit 006 v1, which deliverable types must be generated end-to-end (JSON schema + validate + Markdown/Mermaid export)? → A: **GapAnalysisReport only** E2E; other types schema stubs and/or refuse until evidence
- Q: How should the §8 capability enable/refuse matrix be authored and maintained for v1? → A: **Curated JSON** matrix under `assistant/data/` (human-authored enable/refuse rows with evidence refs)
- Q: How should MCP expose deliverable generation for v1? → A: **Single tool** `generate_deliverable(type, …)` (+ `validate_deliverable`, `capability_list`)
- Q: How should v1 handle deliverable sensitivity (especially confidential assessment-like content)? → A: **Field only in v1** — set `sensitivity`; same `outputs/` tree; stricter isolation deferred to `007`
- Q: How should `assistant/outputs/INDEX.json` behave when many exports accumulate? → A: **Append-only full INDEX** — every successful export; no auto-prune in v1

## User Scenarios & Testing

### User Story 1 — Enable only framework-supported capabilities (P1)

Publish a **curated JSON** enable/refuse matrix under `assistant/data/` (clarify 2026-11-27), authored from `002`/`005` evidence — not auto-enabled from retrieval. Refuse unsupported with structured reasons.

**Acceptance Scenarios**:

1. **Given** matrix published, **When** `capability_list` is called, **Then** only enabled capabilities appear.
2. **Given** assessment criteria absent in framework, **When** assess is requested, **Then** refuse: framework has no criteria for X.
3. **Given** RACI without role evidence, **When** requested, **Then** refuse.

### User Story 2 — Generate grounded multi-format deliverables (P1)

Generate **GapAnalysisReport only** end-to-end as canonical JSON + Markdown/Mermaid (clarify 2026-11-27). AssessmentReport / ActionPlan may exist as schema stubs and/or refuse-until-evidence — not required E2E in v1. Validate schema separately from grounding quality.

**Acceptance Scenarios**:

1. **Given** enabled type + situation, **When** generate runs, **Then** JSON validates against schema and includes sources/provenance.
2. **Given** invalid JSON, **When** validate runs, **Then** errors are returned without writing exports.
3. **Given** successful generate, **When** render runs, **Then** MD (and Mermaid if applicable) land under `assistant/outputs/` only.
4. **Given** recommendation text, **When** inspected, **Then** `kind` distinguishes framework_recommendation vs synthesis.

### User Story 3 — Agent discovery of exports (P1)

`assistant/outputs/INDEX.json` + MCP `lemo://outputs/index` list exports with schema ids. INDEX is **append-only** for every successful export in v1 (clarify 2026-11-27); no auto-prune.

**Acceptance Scenarios**:

1. **Given** a new export, **When** INDEX is read, **Then** it includes id, type, paths, schema **and** prior entries remain.
2. **Given** configured output dir outside framework, **When** export runs, **Then** no files appear under `framework/`.
3. **Given** N successful exports, **When** INDEX is read, **Then** it contains N entries (append-only; no silent drops).

### Edge Cases

- Missing team info for assessment (8.7) → ask or partial refuse.
- Dates/effort not supplied (9.7) → omit or mark unknown; do not invent.
- Planning format: do not force backlog vs waterfall (FR-026).
- Confidential / high sensitivity (clarify 2026-11-27): set `sensitivity` on the deliverable; still write under normal `assistant/outputs/`; do **not** invent separate confidential isolation in 006 (deferred to `007`).

## Requirements

### Program FRs

**FR-024–FR-028**, **FR-006–FR-007**, **FR-025**, **FR-041–FR-042**.

### Phase FRs

- **FR-P5-001**: Capability matrix is **curated JSON** under `assistant/data/`; evidence-gated rows; refuse unsupported (never auto-enable from retrieval alone).
- **FR-P5-002**: Canonical JSON + JSON Schema; separate structural vs grounding checks.
- **FR-P5-003**: Human render Markdown + Mermaid minimum for initial type.
- **FR-P5-004**: Never maintain external PM/backlog systems.
- **FR-P5-005**: Exports only under `assistant/outputs/` (or user dir outside framework/presentation).
- **FR-P5-006**: MCP tools `generate_deliverable(type, …)`, `validate_deliverable`, `capability_list`; INDEX + `lemo://outputs/index` resource. Type must be validated against curated matrix / enabled schemas (clarify 2026-11-27).

## Success Criteria

- **SC-001**: **GapAnalysisReport** end-to-end (JSON + schema validate + MD/Mermaid); other types not required E2E in v1.
- **SC-002**: Unsupported capability refused structurally.
- **SC-003**: Schema validate round-trip; no framework writes.
- **SC-004**: INDEX.json + `lemo://outputs/index` work; **append-only** across successful exports (no auto-prune in v1).
- **SC-005**: OPEN-QUESTIONS 8.x/9.x updated; **ADR-0005** records initial deliverable-type choice (GapAnalysisReport E2E).

## Key Entities

CapabilityDescriptor (from curated matrix), Deliverable, GapAnalysisReport, AssessmentReport (stub), ActionPlan (stub), OutputsIndexEntry — [`data-model.md`](./data-model.md).

## Dependencies

- **Requires:** `005` catalogue/skills; `002`/`005` evidence for enablement.
- **Unblocks:** `007` eval cases for deliverable validity.

## Traceability

| base.md | This feature |
|---------|----------------|
| §8 capabilities | enable/refuse matrix |
| §9 deliverables | JSON+schema, MD/Mermaid, 9.11 discovery |
| FR-024–028 | program FRs |
| FR-025 | no external PM write-back |

## Assumptions

- **v1 E2E type locked:** GapAnalysisReport only (clarify 2026-11-27); AssessmentReport / ActionPlan deferred as stubs/refuse.
- **Capability matrix locked:** curated JSON SoT under `assistant/data/` (clarify 2026-11-27); human-reviewed evidence refs required to enable.
- **MCP generate locked:** single `generate_deliverable(type, …)` (+ validate + capability_list); no per-type generate tools in v1 (clarify 2026-11-27).
- **Sensitivity locked:** required field on deliverables; same outputs tree in v1; path/redaction isolation → `007` (clarify 2026-11-27).
- **INDEX locked:** append-only full history in v1; prune/archive deferred (clarify 2026-11-27).
- Assessment/RACI enabled only with framework criteria/roles (and an enabled matrix row).
- Structural validation ≠ grounding quality (both required).

## Out of scope

Docker/security hardening (`007`); inventing maturity criteria/roles; **full E2E AssessmentReport / ActionPlan** in this phase (stubs/refuse only); **confidential output isolation** beyond the `sensitivity` field (→ `007`); **INDEX auto-prune** (→ later / `007` if needed).

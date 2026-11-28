# Feature Specification: Framework Inspection

**Feature Branch**: `002-framework-inspection`  
**Created**: 2026-11-27  
**Status**: **Excellent define** (2026-11-27) — clarify session complete; ready for AWP execution  
**Chronology**: Delivery Phase **1** (depends on `001-lemo-full-product`)

**Authoritative design source (complete)**: [`design-source/base.md`](./design-source/base.md) ≡ `assistant/base.md`  
**Verbatim owned extracts**: [`design-source/sections-verbatim.md`](./design-source/sections-verbatim.md)  
**Program context**: [`../001-lemo-full-product/spec.md`](../001-lemo-full-product/spec.md)  
**OQ tracker**: [`../OPEN-QUESTIONS.md`](../OPEN-QUESTIONS.md)  
**Contract**: [`contracts/inspection-report.md`](./contracts/inspection-report.md)

**Authority rule:** If this slice and the program spec or design source differ on decided content, the design source wins. Omitting a decided requirement does **not** cancel it.

## Clarifications

### Session 2026-11-27

- Q: Must a human explicitly accept `assistant/docs/framework-inspection.md` before Speckit `003` / AWP Phase 2 shipping may start? → A: **B** — Yes; human must explicitly accept the inspection report before starting `003` / AWP `3.x`.
- Q: During Phase 1, how aggressively should inspection update open questions `3.1`–`3.8` and `base.md` §20? → A: **B** — Update OPEN-QUESTIONS notes/status from observations; tick `base.md` §20 only when fully evidenced.
- Q: What counts as a valid **implicit** relationship example for SC-002 (≥3 implicit)? → A: **B** — Strict-useful: not in MANIFEST parent / map-relations / explicit md link, but evidenced in prose; labelled inferred/non-official.
- Q: For the handoff to Speckit `003`, which inventory outputs are **required** (not optional)? → A: **B** — Markdown artifacts plus `tree.json` required; other JSON optional.
- Q: If inspection finds evidence against the default hybrid catalogue ID strategy, may the report recommend a different strategy without a separate human decision? → A: **B** — Hybrid stays the Phase 1 recommendation unless human approves a deviation; alternatives may be noted as candidates only.

## User Scenarios & Testing

### User Story 1 — Inspect framework structure without modifying it (P1)

An engineer inspects monorepo `framework/` read-only and writes a complete inspection report under `assistant/docs/`, covering tree/MANIFEST, explicit vs implicit relationship evidence, and a catalogue/ID strategy recommendation consistent with the locked **mixed** model (§21 / §19).

**Why P1**: Phase 1 exit in `base.md` §22.3; unblocks `003`/`005`.

**Independent Test**: Report + inventory artifacts exist; `git` shows no framework/presentation writes; examples cite real paths.

**Acceptance Scenarios**:

1. **Given** `framework/` is present, **When** inventory runs, **Then** `assistant/docs/framework-inventory/` contains tree listing (**including `tree.json`**), MANIFEST summary, and relationship samples with **zero** writes under `framework/` or `presentation/`.
2. **Given** inventory exists, **When** the report is drafted, **Then** it includes scope/method, MANIFEST/tree summary, ≥3 explicit examples, ≥3 implicit examples, mixed classification, ID strategy, attestation, and handoffs to `003`/`005`.
3. **Given** mixed is locked, **When** inferred candidates are described, **Then** they are labelled inferred and not presented as official framework statements.
4. **Given** an implicit example is claimed for SC-002, **When** checked, **Then** it is **not** solely a MANIFEST `parent`, `framework-map-relations` entry, or explicit markdown/TOC link — it is evidenced in prose (or equivalent narrative cross-ref) and labelled inferred/non-official.

### User Story 2 — Answer factual open questions 3.1–3.8 with observed evidence (P1)

Inspection observes (does not invent) directory structure, heading/ID consistency, explicit relationship mechanisms, and which concepts appear in MANIFEST vs narrative only — feeding OPEN-QUESTIONS status updates.

**Why P1**: §20 checklist rows for 3.x / relationship facts.

**Acceptance Scenarios**:

1. **Given** MANIFEST and README TOC, **When** summary is written, **Then** kind counts, parented ids, and path coverage are stated with numbers.
2. **Given** framework-map relations and markdown links, **When** explicit section is written, **Then** each mechanism has a concrete path example.
3. **Given** narrative cross-refs without stable edges, **When** implicit section is written, **Then** ≥3 examples show why they are implicit.

### User Story 3 — Preserve full design context while scoping Phase 1 (P1)

Work uses complete `base.md`; later phases remain owed by `003`–`007`.

**Acceptance Scenarios**:

1. **Given** complete design-source, **When** this feature ships, **Then** the report does not claim RAG/MCP/skills/deliverables/packaging are done.
2. **Given** checklist SC-001–SC-003, **When** met, **Then** `checklists/requirements.md` is updated and OPEN-QUESTIONS notes for observed 3.x/4.x advance without falsely closing unrelated OQs.
3. **Given** SC-001–SC-005 appear met, **When** a human has **not** explicitly accepted the inspection report, **Then** Speckit `003` / AWP `3.x` shipping MUST NOT start (AWP `2.7` / `feature.json` advance blocked until acceptance).

### Edge Cases

- MANIFEST node without `parent` — document as root/orphan explicitly.
- Map relations block missing or malformed — record as finding; do not invent edges.
- Duplicate/overlapping labels across parts — note for catalogue ID strategy (3.7); do not merge framework files.
- Templates/examples folders — include in inventory; classify relationship role carefully.
- User-local mods not present in this monorepo checkout — note detection is later (`007`); inspection uses this tree as SoT for Lemo dev.

## Requirements

### Program FRs in scope (full text in `001`)

**FR-001–FR-005, FR-010–FR-015, FR-042–FR-044** as they apply to inspection and catalogue strategy; Phase 1 exit (§22.3).

### Phase FRs

- **FR-P1-001**: Deliver Phase 1 intent only; no RAG/MCP product code required in this feature (optional read-only inventory scripts under `assistant/scripts/` allowed).
- **FR-P1-002**: Preserve full design context via `design-source/base.md`.
- **FR-P1-003**: Constitution path boundaries — assistant-only writes.
- **FR-P1-004**: Report MUST state overall **mixed** classification with rationale citing §21 (model already resolved; inspection documents examples). Implicit examples for SC-002 MUST be **strict-useful**: evidenced narrative connections that are **not** encoded as MANIFEST `parent`, `framework-map-relations`, or explicit markdown/TOC links; always labelled inferred/non-official.
- **FR-P1-005**: Catalogue/ID recommendation MUST **recommend hybrid** (MANIFEST id + section anchors) for Phase 1. Conflicting evidence MAY be documented as **candidate alternatives** only. A non-hybrid strategy MUST NOT become the report’s recommendation unless a human explicitly approves that deviation (may coincide with FR-P1-007 acceptance). Inferred links always labelled.
- **FR-P1-006**: Update `specs/OPEN-QUESTIONS.md` notes/status from Phase 1 observations; tick `base.md` §20 **only** when a checklist row is fully evidenced in this checkout. Do **not** mass-close 3.x OQs on report ship alone; do **not** skip tracker updates entirely.
- **FR-P1-007**: A human MUST explicitly accept `assistant/docs/framework-inspection.md` (chat confirmation or signed checklist note) before starting Speckit `003` or AWP Phase 2 (`3.x`). Meeting SC alone is not sufficient to advance.

### Key Entities

`FrameworkInventoryArtifact`, `InspectionReport`, `RelationshipExample` (explicit|implicit), `CatalogueIdStrategyRecommendation` — see [`data-model.md`](./data-model.md).

## Success Criteria

- **SC-001**: `assistant/docs/framework-inspection.md` exists and cites concrete framework paths (≥10 distinct paths across sections).
- **SC-002**: Report classifies evidence with ≥3 explicit and ≥3 implicit examples and states **mixed**.
- **SC-003**: Zero write operations into `framework/` or `presentation/` (`git` clean for those trees attributable to this work).
- **SC-004**: Inventory artifacts present under `assistant/docs/framework-inventory/`, including **required** `tree.json` plus markdown/text summaries (`tree.txt` or equivalent, `manifest-summary.md`, `relationship-samples.md`). Other JSON forms remain optional.
- **SC-005**: Handoffs to `003` and `005` are explicit in the report.
- **SC-006**: Human acceptance of the inspection report is recorded (Activity note, checklist, or equivalent) before `feature.json` moves to `003` or AWP `3.1` starts.

## Assumptions

- §19 locked: mixed; always abstain; non-Docker (latter not exercised in Phase 1).
- `001` orchestration complete; AWP Phase 0 complete.
- Open 3.x/4.x factual questions are answered by **observation** in the report, not by inventing framework structure.

## Traceability

| base.md | This feature |
|---------|----------------|
| §3 structure | inventory + report |
| §4 catalogue prep | ID strategy recommendation |
| §21 | mixed model; document examples |
| §22.3 Phase 1 | exit criteria |
| FR-012–015, FR-042–044 | program FRs |

## Out of scope

Ingest/embeddings, MCP server, skills productisation, deliverable generation, Docker packaging, modifying framework Markdown.

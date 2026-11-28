# Feature Specification: Knowledge Catalogue and Skills

**Feature Branch**: `005-catalogue-skills`  
**Status**: **Excellent define** (2026-11-27) — clarifications + plan + tasks aligned to AWP 5.0–5.4; ready to ship  
**Chronology**: Delivery Phase **4** (depends on `004` + `002` findings)

**Design**: [`design-source/base.md`](./design-source/base.md) · [`research.md`](./research.md) · [`contracts/catalogue-and-skills.md`](./contracts/catalogue-and-skills.md)  
**Program**: [`../001-lemo-full-product/spec.md`](../001-lemo-full-product/spec.md)

## Clarifications

### Session 2026-11-27

- Q: For v1, where should SkillEntry records come from? → A: **B** — Curated skill catalogue under `assistant/` with mandatory `framework_refs`; `skills_discover` ranks only those entries (never fabricates new skills)
- Q: For v1 catalogue persistence, JSON only vs JSON+SQLite mirror vs SQLite primary? → A: **B** — JSON under `assistant/data/catalogue/` as primary derived store; optional SQLite query mirror (ADR at ship)
- Q: How should CatalogueConcept / relationship inventory be seeded for v1? → A: **A** — Rebuild concepts + explicit edges from MANIFEST/`002`; inferred edges labelled from evidenced samples only
- Q: For CatalogueConcept.type in v1, MANIFEST kind vs abstract enum vs both? → A: **C** — Store both: `type` = mapped abstract enum; `manifest_kind` = raw MANIFEST kind (mapping table in research/ADR)
- Q: Ship first-class Workflow entity in v1, or defer? → A: **B** — Defer Workflow; optional `SkillEntry.steps` only for workflow-like skills

## User Scenarios & Testing

### User Story 1 — Navigate catalogue from concepts (P1)

User/agent browses catalogue entries **rebuilt** from MANIFEST + `002` inspection/inventory (clarify 2026-11-27); opens related concepts with explicit vs inferred labelling. Inferred edges only from evidenced samples and MUST be labelled — not a parallel hand-curated concept taxonomy (unlike curated skills).

**Acceptance Scenarios**:

1. **Given** rebuild from `002` report/inventory + MANIFEST, **When** browse runs, **Then** entries include `id`, `type`, `label`, `source_path`, and `manifest_kind` when from MANIFEST; `type` follows the documented mapping (clarify 2026-11-27).
2. **Given** a concept with inferred edges, **When** related runs, **Then** those edges have `provenance=inferred` and UI/MCP strings say inferred.
3. **Given** no `002` report/inventory, **When** seed/rebuild is attempted, **Then** APIs may exist but seed MUST NOT invent concept inventory (`seed_blocked` / empty with reason).

### User Story 2 — Discover skills from a situation (P2)

NL situation → ranked **curated** SkillEntry list (loaded from `assistant/data/catalogue/` or equivalent); each entry requires `framework_refs`; no invented skills. Discovery ranks curated entries only — it MUST NOT auto-create SkillEntry records from retrieval hits.

**Acceptance Scenarios**:

1. **Given** valid curated skill entries with refs, **When** discover runs, **Then** results include purpose/situations/refs and are a subset of the curated catalogue.
2. **Given** a skill missing `framework_refs`, **When** validate/load runs, **Then** it is rejected (not loaded).
3. **Given** retrieval hits that look like a skill but no curated SkillEntry exists, **When** discover runs, **Then** no new skill is fabricated — only curated entries may appear.

### User Story 3 — Document skills for people and agents (P2)

`assistant/docs/skills-catalogue.md` + MCP resources/prompts; §4.4 v1: no maintainer gate (inferred labelled only).

**Acceptance Scenarios**:

1. **Given** docs published, **When** read, **Then** §4.4 v1 policy is explicit.
2. **Given** MCP catalogue, **When** compared to live tools, **Then** they align.

### Edge Cases

- Concept types absent from framework → omit from enum usage.
- Relationship type not evidenced → do not emit.
- Multi-domain situations → union of skills/concepts with sources (`docs/product-ux.md` 2.5).

## Requirements

### Program FRs

**FR-014, FR-015, FR-023**, related **FR-004, FR-010, FR-030–FR-031, FR-041, FR-042**.

### Phase FRs

- **FR-P4-001**: CatalogueConcept + Relationship model per data-model; hybrid IDs default. **v1 persistence:** rebuildable JSON under `assistant/data/catalogue/` is the primary derived store; optional SQLite mirror for query (clarify 2026-11-27; ADR at ship). **Typing:** `type` + `manifest_kind` both stored (clarify 2026-11-27).
- **FR-P4-002**: Inferred MUST be labelled; §4.4 v1 no blocking maintainer review.
- **FR-P4-003**: SkillEntry requires framework_refs; distinguish knowledge vs skills (workflows deferred). **v1 skills are curated under `assistant/`** (clarify 2026-11-27); discover ranks curated entries only — never auto-extracts or fabricates SkillEntry from framework text alone. **No first-class Workflow entity in v1** — optional `steps` on SkillEntry only (clarify 2026-11-27).
- **FR-P4-004**: MCP tools: catalogue_browse, catalogue_get_related, skills_discover (+ resources/prompts).
- **FR-P4-005**: Concept/relationship seed **rebuilds** from MANIFEST + `002` artifacts (clarify 2026-11-27); inferred edges labelled from evidenced samples only. Do not invent. Skills remain curated (FR-P4-003).

## Success Criteria

- **SC-001**: Browse/related work on real seeded inventory.
- **SC-002**: Inferred edges always labelled in MCP payloads/docs.
- **SC-003**: Invalid skills without refs rejected.
- **SC-004**: skills-catalogue.md + §4.4 v1 published.
- **SC-005**: No framework/presentation writes; OPEN-QUESTIONS 4.x/7.x updated.

## Key Entities

CatalogueConcept, Relationship, SkillEntry — [`data-model.md`](./data-model.md). Workflow deferred (optional `SkillEntry.steps` only).

## Dependencies

- **Requires:** `004` MCP/hex; `002` inspection report for seeding.
- **Unblocks:** `006` evidence for which capabilities/skills exist.

## Traceability

| base.md | This feature |
|---------|----------------|
| §4 catalogue | concepts + relationships |
| §4.4 | v1 no maintainer gate |
| §7 skills | SkillEntry schema + discover |
| §21 mixed | inferred labelled |
| FR-014–015, FR-023 | program FRs |

## Assumptions

- Hybrid IDs unless inspection contradicts.
- JSON catalogue files rebuildable under `assistant/data/catalogue/`; Markdown remains SoT; optional SQLite mirror only (clarify 2026-11-27).
- If inspection missing, ship APIs/schemas only — empty seed with explicit reason.
- **Skills v1:** curated `skills.json` (or equivalent) under `assistant/data/catalogue/` with mandatory `framework_refs`; discover ranks that set only (clarify 2026-11-27).
- **Concepts/relationships v1:** rebuild from MANIFEST + `002`; not fully curated like skills (clarify 2026-11-27).
- **Concept typing v1:** both `type` (mapped enum) and `manifest_kind` (clarify 2026-11-27).
- **Workflow v1:** deferred; optional `SkillEntry.steps` only (clarify 2026-11-27).

## Out of scope

Deliverable generation (`006`); full packaging (`007`); inventing skills not in framework; **first-class Workflow entity** (deferred; use `SkillEntry.steps` only — clarify 2026-11-27).

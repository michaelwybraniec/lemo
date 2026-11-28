# Research: Knowledge Catalogue and Skills (005)

**Date**: 2026-11-27 (post-clarify refresh)  
**Design:** `assistant/base.md` §4, §7 · **Depends:** `002` + `004` shipped

## Locked (pre-clarify)

- Mixed relationships; inferred **must** be labelled
- Skills ≠ MCP primitives
- Hybrid catalogue IDs provisional (MANIFEST id + section anchors)

## Clarify decisions (2026-11-27)

### Skills source

- **Decision:** Curated `skills.json` under `assistant/data/catalogue/`; discover ranks only those entries; mandatory `framework_refs`.
- **Rationale:** Prevents inventing skills from retrieval noise; keeps evidence gate explicit; human-reviewable diffs.
- **Alternatives:** Auto-extract from MANIFEST; hybrid inferred candidates; ephemeral retrieval-shaped suggestions.

### Persistence

- **Decision:** JSON primary derived store; optional SQLite query mirror (ADR at ship if used).
- **Rationale:** Diffable CI artifacts; Markdown/MANIFEST remain SoT; avoids forcing app-DB schema for v1.
- **Alternatives:** JSON-only forever; SQLite primary; rows only in `lemo-app.sqlite`.

### Concept / relationship seed

- **Decision:** Rebuild from MANIFEST + `002` inspection/inventory; inferred edges only when evidenced + labelled.
- **Rationale:** Aligns with inspection SoT; no parallel hand-curated concept taxonomy.
- **Alternatives:** Fully curated concepts; retrieval-metadata-only projection.

### Concept typing

- **Decision:** Store both `type` (mapped abstract enum) and `manifest_kind` (raw).
- **Rationale:** Browse filters stay stable; inspection fidelity preserved.
- **Alternatives:** MANIFEST kind as `type` only; abstract enum only; free string.

Provisional map:

| MANIFEST `kind` | `type` |
|-----------------|--------|
| `overview` | `overview` |
| `part` | `domain` |
| `dimension` | `domain` |
| `section` | `practice` |
| `phase` | `process` |
| _(unmapped)_ | `other` |

### Workflow

- **Decision:** Defer first-class Workflow; optional `SkillEntry.steps` only.
- **Rationale:** Smaller Phase 4 surface; skills catalogue must land first.
- **Alternatives:** Ship Workflow entity; `is_workflow` flag on SkillEntry.

## Inputs from 002

| Input | Used for |
|-------|----------|
| Concept kinds / MANIFEST | `manifest_kind` + mapped `type` |
| Explicit hierarchy / relations | `provenance=explicit` edges |
| Implicit candidates / samples | `provenance=inferred` edges (labelled) |
| Practices wording | Authoring curated skills' `framework_refs` |

## Relationship types (provisional §4.3)

`parent_of` | `related_to` | `supports` | `depends_on` | `prerequisite` | `implements` | `contributes_to`

Only emit types evidenced; do not force full taxonomy.

## §4.4 Maintainer review

**v1:** no blocking maintainer gate. Inferred: `provenance=inferred`, `label_for_ui` contains “inferred”. Optional review later (OPEN-QUESTIONS).

## Skills schema scaffold (§7)

| Field | Required | Notes |
|-------|----------|-------|
| id | yes | stable |
| title | yes | |
| purpose | yes | |
| situations | yes | when to use |
| inputs | no | |
| outputs | no | |
| prerequisites | no | skill/concept ids |
| framework_refs | yes | paths / manifest ids |
| steps | no | workflow-like only (no Workflow entity) |
| evidence_only | yes | always true for v1 |

Discovery: NL → retrieval signal → rank **curated** skills (reuse RetrievalPort); never create SkillEntry from hits.

## MCP additions (extend 004 registry)

| Kind | Name |
|------|------|
| tool | `catalogue_browse` |
| tool | `catalogue_get_related` |
| tool | `skills_discover` |
| resource | `lemo://catalogue/{id}` |
| prompt | `discover_skills_for_situation` |

Must update live `TOOL_REGISTRY` / capability catalogue (CI + health match).

## Package layout

Implement under `assistant/src/lemo/` (not flat `src/application/`). Plan structure supersedes pre-004 paths.

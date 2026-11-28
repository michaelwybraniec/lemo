# Data Model: Framework Inspection (002)

## FrameworkInventoryArtifact

| Field | Type | Required | Notes |
|-------|------|----------|-------|
| kind | enum | yes | `tree` \| `manifest_summary` \| `relationship_samples` |
| path | string | yes | Under `assistant/docs/framework-inventory/` |
| generated_at | datetime | yes | |
| framework_root | string | yes | e.g. repo-relative `framework/` |
| notes | string | no | |

### tree artifacts (both required for SC-004 / `003` handoff)

| Artifact | Role |
|----------|------|
| `tree.json` | **Required** — machine list (`file_count`, `files[]`) |
| `tree.txt` | **Required** — human-readable listing (+ README outline) |

MUST cover README TOC targets + full walk of `framework/` files (at least all `.md` and `MANIFEST.json`).

### manifest_summary (`manifest-summary.md` required; extra JSON optional)

```json
{
  "manifest_version": "string",
  "node_count": 0,
  "counts_by_kind": {"section": 0},
  "nodes_with_parent": 0,
  "roots": [{"id": "…", "label": "…", "path": "…"}],
  "sample_parent_edges": [{"id": "…", "parent": "…"}]
}
```

### relationship_samples

Copied excerpts from `framework/overview/framework-map.md` — **evidence only**.

## RelationshipExample

| Field | Type | Notes |
|-------|------|-------|
| provenance | enum | `explicit` \| `implicit` |
| mechanism | string | `manifest_parent` \| `framework_map_relations` \| `markdown_link` \| `toc_link` \| `narrative_cross_ref` |
| from_path | string | |
| to_path_or_id | string | |
| quote_or_evidence | string | Short; path cite required |
| report_section | string | |

**Validation (implicit):** `mechanism` MUST NOT be only `manifest_parent`, `framework_map_relations`, `markdown_link`, or `toc_link`. Use `narrative_cross_ref` (or equivalent) and label inferred/non-official.

## InspectionReport

Logical document `assistant/docs/framework-inspection.md` — sections per [`contracts/inspection-report.md`](./contracts/inspection-report.md).

| Field (logical) | Notes |
|-----------------|-------|
| mixed_classification | Must be `mixed` with rationale |
| catalogue_id_strategy | **Recommend hybrid**; alternatives = candidates unless human-approved |
| deferred_open_questions | OQ ids still open |
| handoffs | `003`, `005` |
| attestation | Read-only + how verified |
| human_acceptance | Required before `003` (SC-006); recorded outside or in Activity |

## CatalogueIdStrategyRecommendation

| Option | Phase 1 role |
|--------|----------------|
| A MANIFEST id only | Candidate note only |
| B path + heading slug | Candidate note only |
| **C Hybrid** | **Required recommendation** unless human approves deviation |

## Non-goals

No Chroma/SQLite schemas; no SkillEntry persistence.

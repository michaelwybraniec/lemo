# Data Model: Capabilities & Deliverables (006)

**Post-clarify 2026-11-27:** curated matrix; GapAnalysis E2E only; sensitivity field; append-only INDEX.

## CapabilityDescriptor

| Field | Type | Notes |
|-------|------|-------|
| id | string | e.g. `gap_analysis` |
| title | string | |
| enabled | bool | From curated matrix only |
| refuse_reason | string? | When disabled |
| evidence_refs | list[object\|string] | Paths / manifest ids / inspection notes |
| deliverable_types | string[] | Types this capability may generate |
| mcp_tool | string? | Informational; generate is shared tool |

**Load rules:** Matrix file SoT; disabled rows never appear in `capability_list` enabled set (or appear with `enabled=false` — prefer **enabled-only** list for MCP). Never flip `enabled` from retrieval alone.

## Deliverable (canonical)

| Field | Type | Required | Notes |
|-------|------|----------|-------|
| id | string | yes | ULID/UUID |
| type | string | yes | Must be enabled in matrix / schema allowlist |
| title | string | yes | |
| created_at | string | yes | ISO-8601 |
| framework_version | string | yes | |
| framework_commit | string | no | |
| sensitivity | enum | yes | `public` \| `internal` \| `confidential` (field only in v1) |
| generator_version | string | yes | |
| sources | SourceRef[] | yes | |
| claims_kind_summary | object | no | counts by kind |
| body | object | yes | Type-specific |

### SourceRef

`{ "path": "…", "heading_path": [], "chunk_id": "…", "manifest_id": null }`

## GapAnalysisReport.body (v1 E2E)

| Field | Type | Notes |
|-------|------|-------|
| situation | string | |
| in_scope_concepts | string[] | Catalogue/manifest ids |
| gaps | GapItem[] | |
| covered | CoveredItem[] | |
| recommendations | RecItem[] | |

### GapItem / CoveredItem

`{ description, framework_refs[], severity? }`

### RecItem

`{ text, kind: framework_recommendation|synthesis, framework_refs[] }`

## AssessmentReport.body (stub / refuse in v1)

`{ subject, criteria_refs[], scores[], gaps[], evidence[] }` — do **not** ship E2E generate; refuse type unless later unlocked.

## ActionPlan.body (stub / refuse in v1)

`{ situation, objectives[], steps[{title, framework_refs[], effort?}], assumptions[] }` — no invented dates; not E2E in v1.

## ValidationResult

`{ ok: bool, errors: [{path, message}], warnings: [], grounding_ok?: bool, grounding_notes?: [] }`  
Structural vs grounding reported separately.

## OutputsIndexEntry

```json
{
  "id": "…",
  "type": "gap_analysis",
  "title": "…",
  "created_at": "…",
  "path_json": "assistant/outputs/gap_analysis/….json",
  "path_md": "assistant/outputs/gap_analysis/….md",
  "schema_id": "assistant/schemas/deliverables/gap_analysis.schema.json",
  "sensitivity": "internal"
}
```

**INDEX.json:** `{ "entries": [ OutputsIndexEntry, … ] }` — **append-only** on successful export (clarify); never silently drop prior entries in v1.

## SQLite (optional)

`deliverable_record(id, type, path_json, created_at, sensitivity)` — files remain canonical.

## Schema files

- E2E: [`../../../schemas/deliverables/gap_analysis.schema.json`](../../../schemas/deliverables/gap_analysis.schema.json)  
- Stubs optional: `assessment.schema.json`, `action_plan.schema.json`  
- Index: [`../../../schemas/README.md`](../../../schemas/README.md)

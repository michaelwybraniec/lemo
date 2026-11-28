# Data Model: Gap evidence fidelity (009)

Extends `008` RepoEvidence / `006` GapAnalysis. Package map: `application/repo_evidence/` + `application/deliverables/`.

## RepoCoveredItem

| Field | Type | Required | Notes |
|-------|------|----------|-------|
| description | string | yes | Product finding |
| framework_refs | string[] | yes | Framework paths that **interpret** the finding (may be empty only if marked synthesis) |
| local_evidence_paths | string[] | no | Relative paths under `repo_path` that support the claim |

**Rule**: Appears only in `body.covered`. Must not be a raw retrieval dump.

## FrameworkContextItem

| Field | Type | Required | Notes |
|-------|------|----------|-------|
| description | string | yes | Short excerpt / orientation text from framework retrieval |
| framework_refs | string[] | yes | Source paths |

**Rule**: Appears in `body.framework_context` — never in `body.covered`.

## ApplicabilityMark

| Field | Type | Required | Notes |
|-------|------|----------|-------|
| scope | string | yes | e.g. `dimension:12`, `phase:5` |
| status | string | yes | `in_scope` \| `unknown` \| `out_of_scope` |
| reason | string | yes | Short human reason |
| framework_refs | string[] | no | Supporting framework paths when status is in_scope or explaining N/A |

## AllowlistedEvidencePath (behaviour)

Same `LocalEvidenceRef` as 008, with:

| Change | Notes |
|--------|-------|
| `path` | Relative POSIX from `repo_path`, may include subdirs (`assistant/README.md`) |
| depth | 0..2 from root; basename must match allowlist |
| skip dirs | `.git`, `node_modules`, `.venv`, `venv`, `__pycache__`, `.tox`, `dist`, `build`, `.cursor`, other `.*` dirs |

## DimensionMappingRule (logical)

| Local signal | Allowed framework mapping |
|--------------|---------------------------|
| Missing Dockerfile/compose | **Not** Dimension 12; omit or non-Dim-12 “packaging not evidenced” without claiming Twelve Dimensions ops maturity |
| README / manifest / scripts | Phase 1 / Dim 8 / templates as today (008) when justified |
| Ownership / monitoring / severity / recover language in evidence or situation | Dim 12 / Phase 5 with real refs |
| Local-only product signal | ApplicabilityMark `out_of_scope` for Dim 12 / Phase 5 |

## GapAnalysisReport body (additive)

| Field | Type | Required | Notes |
|-------|------|----------|-------|
| covered | RepoCoveredItem[] | yes | **Repo-backed only** after 009 |
| framework_context | FrameworkContextItem[] | no | Retrieval orientation; default [] |
| applicability | ApplicabilityMark[] | no | Present when US5 logic runs |
| local_evidence | LocalEvidenceRef[] | no | Unchanged from 008 |
| in_scope_concepts | array | yes | Populated when derivable (US4); else [] with note |
| gaps / recommendations | unchanged shape | yes | Must obey DimensionMappingRule |

## Deliverable.framework_version

| Source priority | Notes |
|-----------------|-------|
| 1. `options.framework_version` if non-empty | Explicit override |
| 2. `framework/MANIFEST.json` `version` | Default when healthy |
| 3. `"unknown"` | Only if unreadable; grounding note required |

## Relationships

```text
RepoEvidenceBundle (depth ≤ 2)
  → gap_synth → gaps + RepoCoveredItem[] + recommendations
  → applicability heuristic → ApplicabilityMark[]
framework retrieval hits
  → FrameworkContextItem[]  (not Covered)
MANIFEST version + concept derive
  → Deliverable.framework_version + in_scope_concepts
```

## Validation rules

1. No gap may cite Dim 12 refs solely because packaging files are missing.
2. Every `covered[]` item that claims product evidence SHOULD include `local_evidence_paths` when `local_evidence` is non-empty.
3. `framework_context` items MUST have non-empty `framework_refs`.
4. `out_of_scope` Dim 12/Phase 5 → no packaging-as-Dim-12 gaps for that generate.

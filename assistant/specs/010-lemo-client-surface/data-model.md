# Data Model: Lemo Client Surface (010)

**Date**: 2026-11-28 · **Spec**: [spec.md](./spec.md) · **Research**: [research.md](./research.md)

Persisted in **`assistant/data/lemo-app.sqlite`** (app/ops). Framework index DB unchanged. Ephemeral turn payloads may also stream as DTOs without durable write until turn completes.

## Entities

### ClientSession

| Field | Type | Notes |
|-------|------|-------|
| id | string (UUID) | Stable session id |
| title | string | Derived from first situation snippet |
| created_at | datetime | UTC |
| updated_at | datetime | UTC |
| situation | string \| null | Latest / primary situation text |
| scope_state | enum | `none` \| `proposed` \| `accepted` \| `narrowed` \| `broadened` |
| scope_json | JSON | Current ScopeProposal payload |
| repo_path | string \| null | Absolute local path when bound |
| presentation_level | string \| null | executive \| practice \| diagram \| checklist \| working_document |
| status | enum | `active` \| `archived` |

**Validation**: `repo_path` if set must be absolute; bare remote URLs rejected before persist (policy in application layer).

### Message

| Field | Type | Notes |
|-------|------|-------|
| id | string (UUID) | |
| session_id | FK → ClientSession | |
| role | enum | `user` \| `assistant` \| `system` |
| created_at | datetime | |
| text | string | Human-visible prose (may be empty if structured-only) |
| structured_json | JSON \| null | ScopeProposal, GroundedAnswerView, Refuse, etc. |
| coverage_status | string \| null | `covered` \| `partial` \| `abstain` when applicable |

### ScopeProposal

| Field | Type | Notes |
|-------|------|-------|
| areas | list[{id, label, kind}] | dimension / phase / practice / domain |
| rationale | string | Why these areas |
| multi_domain | bool | Union labelled when true |
| confirm_options | list | `accept` \| `narrow` \| `broaden` |
| state | enum | proposed / accepted / narrowed / broadened |

### GroundedAnswerView

| Field | Type | Notes |
|-------|------|-------|
| status | enum | covered \| partial \| abstain |
| claims | list[{text, kind, source_chunk_ids}] | From GroundingResult |
| citations | list[Citation] | Inspectable |
| gaps | list[string] | Partial only |
| abstain_reason | string \| null | |
| presentation_level | string \| null | |
| prose | string | Optional LLM phrasing; must not contradict status |

**Invariant**: If `status=abstain`, prose MUST NOT introduce framework doctrine or general-knowledge advice framed as framework-backed.

### Citation

| Field | Type | Notes |
|-------|------|-------|
| chunk_id | string \| null | |
| path | string | Framework-relative path |
| heading_path | list[string] | |
| excerpt | string | Short |
| official_or_local | string | official \| local_mod \| local_add (as exposed today) |
| score | number \| null | Optional display |

### ArtefactRef

| Field | Type | Notes |
|-------|------|-------|
| deliverable_id | string | From generate |
| type | string | `gap_analysis` for v1 |
| title | string | |
| markdown_path | string | Under `assistant/outputs/` |
| json_path | string \| null | |
| mermaid_path | string \| null | |
| validation_ok | bool | |
| grounding_ok | bool \| null | |
| refuse_reason | string \| null | When capability refused |
| created_at | datetime | |

### CatalogueView / RelatedEdge / SkillSuggestion

View models mapped from existing catalogue/skills services — no parallel catalogue store.

| Entity | Key fields |
|--------|------------|
| CatalogueConceptView | id, type, manifest_kind, title, path, provenance |
| RelatedEdgeView | target_id, provenance (`explicit`\|`inferred`), label |
| SkillSuggestion | id, name, purpose, applicability, framework_refs[], rank |

### LocalAssessmentBinding

| Field | Type | Notes |
|-------|------|-------|
| session_id | FK | |
| repo_path | string | Absolute |
| outcome | enum | `accepted` \| `refused` |
| refuse_code | string \| null | e.g. `remote_repo_url_without_path` |
| bound_at | datetime | |

### TrustSnapshot

Ephemeral (from health/diagnostics); may cache briefly in UI, not a source of truth.

| Field | Notes |
|-------|-------|
| framework_ok | |
| index_ok | |
| catalogue_match | |
| connectivity | connected \| unreachable |
| cloud_disclosure | static copy + whether LLM key configured |

### WorkingMemorySnapshot

Derived (not independently authored truth):

| Field | Notes |
|-------|-------|
| scope_state / scope summary | |
| last_coverage_status | covered \| partial \| abstain \| null |
| evidence_binding | unbound \| accepted path \| refused |
| framework_version | |
| local_mod_caution | bool |
| presentation_level | |
| last_artefact_id | |
| working_context_id / name | |
| capabilities_summary | enabled ids |

### EvidenceSplitView

| Field | Notes |
|-------|-------|
| framework_says | list[{text, citations}] |
| product_shows | list[{text, evidence_paths}] |
| unknown | list[UnknownItem refs] |

### UnknownItem

| Field | Type | Notes |
|-------|------|-------|
| id | string | |
| session_id | FK | |
| kind | enum | gap \| abstain \| need_from_user |
| text | string | |
| status | enum | open \| user_provided \| dismissed |
| user_note | string \| null | never a framework citation |
| source_turn_id | string \| null | |

### OrientationMapState

| Field | Notes |
|-------|-------|
| dimensions | 1..12 → {highlighted, reason?} |
| phases | 1..7 → {highlighted, reason?} |
| invented_scores_forbidden | always true |

### PresentationLevel

`executive` \| `practice` \| `diagram` \| `checklist` \| `working_document` — sticky on ClientSession.

### GuidedJourney

| Field | Notes |
|-------|-------|
| id | e.g. `phase-01-understand-current-state` |
| session_id | FK |
| step | situation \| scope \| evidence \| orient \| generate \| review |
| status | active \| completed \| exited |

### WorkingContext

| Field | Type | Notes |
|-------|------|-------|
| id | string | |
| name | string | required |
| org_product_label | string \| null | |
| notes | string \| null | constraints; not framework doctrine |
| default_repo_path | string \| null | validated on use |
| default_presentation_level | string \| null | |
| default_scope_hints_json | JSON \| null | |
| created_at / updated_at | datetime | |

### AgentPacket

| Field | Notes |
|-------|-------|
| kind | deliverable \| grounded_answer |
| deliverable_id / message_id | |
| paths | markdown/json as applicable |
| coverage_or_refuse | must preserve abstain/refuse |
| framework_refs | as available |

### CapabilitySpineItem

| Field | Notes |
|-------|-------|
| capability_id | from matrix |
| enabled | bool |
| refuse_reason | string \| null |
| follow_on_label | informational only |

## Relationships

```text
WorkingContext 0..1──* ClientSession
ClientSession 1──* Message
ClientSession 1──0..1 ScopeProposal (embedded scope_json)
ClientSession 0..* ArtefactRef (via message structured_json and/or link table)
ClientSession 0..1 LocalAssessmentBinding
ClientSession 1──* UnknownItem
ClientSession 0..1 GuidedJourney
GroundedAnswerView *──* Citation
EvidenceSplitView → UnknownItem*
ClientSession → WorkingMemorySnapshot (derived)
```

## State machines

### Scope

```text
none → proposed → accepted
              ↘ narrowed → proposed (re-offer)
              ↘ broadened → proposed (re-offer)
```

Deep explain / GapAnalysis **should** run with `accepted` (or explicit continue-with-proposed). Mid-generate scope change → cancel or finish prior scope (no mixed artefact).

### Deliverable generate (client-visible)

```text
idle → queued → running → succeeded | failed | refused
```

## Persistence sketch (SQLite)

```sql
-- illustrative; exact DDL in implementation tasks
CREATE TABLE client_sessions (
  id TEXT PRIMARY KEY,
  title TEXT NOT NULL,
  created_at TEXT NOT NULL,
  updated_at TEXT NOT NULL,
  situation TEXT,
  scope_state TEXT NOT NULL,
  scope_json TEXT,
  repo_path TEXT,
  presentation_level TEXT,
  status TEXT NOT NULL
);

CREATE TABLE client_messages (
  id TEXT PRIMARY KEY,
  session_id TEXT NOT NULL REFERENCES client_sessions(id),
  role TEXT NOT NULL,
  created_at TEXT NOT NULL,
  text TEXT NOT NULL,
  structured_json TEXT,
  coverage_status TEXT
);

CREATE TABLE client_artefact_links (
  session_id TEXT NOT NULL,
  deliverable_id TEXT NOT NULL,
  type TEXT NOT NULL,
  markdown_path TEXT,
  created_at TEXT NOT NULL,
  PRIMARY KEY (session_id, deliverable_id)
);

CREATE TABLE working_contexts (
  id TEXT PRIMARY KEY,
  name TEXT NOT NULL,
  org_product_label TEXT,
  notes TEXT,
  default_repo_path TEXT,
  default_presentation_level TEXT,
  default_scope_hints_json TEXT,
  created_at TEXT NOT NULL,
  updated_at TEXT NOT NULL
);

CREATE TABLE client_unknowns (
  id TEXT PRIMARY KEY,
  session_id TEXT NOT NULL REFERENCES client_sessions(id),
  kind TEXT NOT NULL,
  text TEXT NOT NULL,
  status TEXT NOT NULL,
  user_note TEXT,
  source_turn_id TEXT,
  created_at TEXT NOT NULL
);

CREATE TABLE client_journeys (
  id TEXT PRIMARY KEY,
  session_id TEXT NOT NULL REFERENCES client_sessions(id),
  journey_key TEXT NOT NULL,
  step TEXT NOT NULL,
  status TEXT NOT NULL,
  updated_at TEXT NOT NULL
);
```

Add `working_context_id`, `presentation_level`, `journey_mode` columns on `client_sessions` as needed.

## Mapping to existing domain

| Client concept | Existing source |
|----------------|-----------------|
| GroundedAnswerView | `GroundingResult` / ExplainService |
| Citations | RetrievalHit fields |
| EvidenceSplitView | GroundingResult + repo evidence + gaps (`009` fidelity) |
| OrientationMapState | Dimension/Phase ids from framework/catalogue/manifest |
| Catalogue / related | catalogue browse/related |
| Skills | skills_discover |
| ArtefactRef | deliverables generate + outputs INDEX |
| AgentPacket | same deliverable/grounding DTOs |
| CapabilitySpineItem | capability_list / matrix |
| TrustSnapshot | health + diagnostics |
| Refuse | capability matrix refuse reasons |
| repo_path policy | 008 url_detect / RepoEvidenceService |
| WorkingContext / UnknownItem / Journey | new app DB tables (not framework index) |
| PassageView | fs_framework reader (RO) |
| GlossaryTip | framework glossary / catalogue |
| TemplateRef / working copy | RO templates + assistant outputs/drafts |
| EvidenceAttachment | assistant data blobs + session FK |
| ArtefactCompareView | pair of outputs INDEX entries |
| StakeholderExport | derived file under outputs |
| DraftAutosave / EgressAuditEntry / OperatorFeedback | app DB |

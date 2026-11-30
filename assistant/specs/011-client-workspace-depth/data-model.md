# Data Model: Client workspace depth (011)

**Date**: 2026-11-28 · **Spec**: [spec.md](./spec.md) · **Research**: [research.md](./research.md)

Builds on [`../010-lemo-client-surface/data-model.md`](../010-lemo-client-surface/data-model.md). Persist in **`assistant/data/lemo-app.sqlite`**. Framework index unchanged.

## Entities (delta / emphasis)

### JourneyRun (extends `client_journeys`)

| Field | Type | Notes |
|-------|------|-------|
| id | string (UUID) | |
| session_id | FK → ClientSession | |
| journey_key | string | e.g. `phase-01-…` |
| phase | int 1–7 | Denormalised for UI |
| step | enum | `situation` \| `scope` \| `evidence` \| `orient` \| `generate` \| `review` |
| status | enum | `active` \| `completed` \| `exited` |
| skip_flags_json | JSON \| null | Optional labelled skips (e.g. `{"scope":"user_skipped"}`) |
| updated_at | datetime | |

**Validation**: Advance refused while `step=scope` and session `scope_state` ∈ {`none`,`proposed`} unless Accept/Narrow/Broaden applied or explicit labelled skip recorded.

### JourneyStepDef (catalogue, not necessarily DB rows)

| Field | Type | Notes |
|-------|------|-------|
| id | string | step id |
| phase | int \| null | null = shared across phases |
| title | string | Operator-visible |
| entry_hint | string | What to do |
| exit_criteria | list[string] | Machine-checkable codes: `scope_confirmed`, `situation_nonempty`, `artefact_linked`, … |

### SkillMicroFlowResult (DTO)

| Field | Type | Notes |
|-------|------|-------|
| skill_id | string | |
| outcome | enum | `step_completed` \| `refused` |
| steps_done | list[{id, label, effect}] | Concrete effects (situation_set, scope_proposed, passage_opened, …) |
| refuse | object \| null | code + message when refused |
| next_hint | string \| null | What the operator should do next |

### UnknownResolution (existing table; UI contract)

| Field | Type | Notes |
|-------|------|-------|
| id | FK unknown | |
| action | enum | `user_provided` \| `dismiss` |
| note | string | Required non-empty for `user_provided`; optional/required-for-dismiss per FR |

**Validation**: Debris texts never appear in open list (010 sanitize). Kind labels: `need-from-you` \| `framework-cannot-answer`.

### HumanReviewKit (docs entity)

| Field | Type | Notes |
|-------|------|-------|
| id | string | `brand-sc007` \| `usability-sc003-sc009` |
| script_path | path under assistant/docs | |
| score_sheet | checklist items | |
| closes_criteria | list | SC ids — only when humans complete |

## State transitions

### Journey

```
start → situation → scope → evidence → orient → generate → review → completed
                ↘ exit → exited (session kept)
```

- `scope → evidence` only if scope confirmed or labelled skip  
- `generate → review` allowed on refuse (refuse visible) or success (artefact linked)

### Scope (unchanged from 010, enforced on journey/skill)

```
none → proposed ⇄ (propose from map/skill/journey)
proposed → accepted | narrowed | broadened
```

Mega-cap: ≤3 dimensions, ≤2 phases on proposal/merge.

### Unknown

```
open → user_provided | dismissed
```

## Relationships

- JourneyRun 1—1 active per session (or latest active)  
- SkillMicroFlowResult ephemeral per invoke; may write session situation / scope_json  
- UnknownResolution updates `client_unknowns`  
- HumanReviewKit does not mutate runtime data

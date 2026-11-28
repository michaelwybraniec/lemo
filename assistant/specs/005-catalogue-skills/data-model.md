# Data Model: Catalogue & Skills (005)

**Post-clarify 2026-11-27.** Package map: models under `assistant/src/lemo/domain/catalogue/`; JSON under `assistant/data/catalogue/`.

## CatalogueConcept

| Field | Type | Required | Notes |
|-------|------|----------|-------|
| id | string | yes | Prefer MANIFEST id; else `path#anchor` |
| type | string | yes | Mapped abstract enum: overview\|domain\|practice\|process\|skill\|role\|outcome\|glossary\|other (clarify 2026-11-27) |
| label | string | yes | |
| source_path | string | yes | |
| heading | string | no | |
| passage_excerpt | string | no | Short |
| framework_version | string | no | |
| manifest_kind | string | yes\* | Raw MANIFEST `kind` when rebuilt from MANIFEST (\*required for MANIFEST-sourced concepts; clarify 2026-11-27) |
| metadata | object | no | |

## Relationship

| Field | Type | Required | Notes |
|-------|------|----------|-------|
| id | string | yes | Stable |
| from_id | string | yes | |
| to_id | string | yes | |
| type | string | yes | parent_of\|related_to\|supports\|depends_on\|prerequisite\|implements\|contributes_to |
| provenance | enum | yes | `explicit` \| `inferred` |
| evidence_path | string | no | |
| evidence_quote | string | no | |
| label_for_ui | string | yes | MUST include “inferred” when provenance=inferred |
| confidence | float | no | Optional 0–1 for inferred |

## SkillEntry

| Field | Type | Required | Notes |
|-------|------|----------|-------|
| id | string | yes | |
| title | string | yes | |
| purpose | string | yes | |
| situations | string[] | yes | |
| inputs | string[] | no | |
| outputs | string[] | no | |
| prerequisites | string[] | no | skill/concept ids |
| framework_refs | object[] | **yes** | `{path, heading?, manifest_id?}` — reject if empty |
| steps | string[] | no | Workflow-like |
| evidence_only | bool | yes | Always true for v1 |
| _(source)_ | — | — | **v1 curated** under `assistant/data/catalogue/` (clarify 2026-11-27); not auto-extracted |

## Workflow (deferred — clarify 2026-11-27)

First-class Workflow entity is **out of scope for v1**. Workflow-like behaviour uses optional `SkillEntry.steps` only. Revisit in a later feature if needed.

## Persistence (clarify 2026-11-27)

**Primary derived store:** JSON under `assistant/data/catalogue/` (`concepts.json`, `relationships.json`, `skills.json`).  
**Optional:** SQLite query mirror (not required to ship browse/discover if JSON adapters suffice). Document choice/detail in ADR at ship.  
Do **not** treat SQLite or JSON as SoT over framework Markdown.

## Rebuild

**Concepts + relationships:** MUST be rebuildable from framework MANIFEST + `002` artifacts (+ ingest metadata as available); inferred edges only when evidenced and labelled (clarify 2026-11-27).  
**Skills:** curated file(s), not auto-rebuilt from MANIFEST alone.  
JSON is not SoT over Markdown.

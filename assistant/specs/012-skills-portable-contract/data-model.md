# Data Model: Skills portable contract (012)

**Extends** [`../005-catalogue-skills/data-model.md`](../005-catalogue-skills/data-model.md) `SkillEntry`.  
**SoT**: curated `assistant/data/catalogue/skills.json` (not auto-rebuilt from MANIFEST).

## SkillEntry (extended)

| Field | Type | Required | Notes |
|-------|------|----------|-------|
| id | string | yes | Stable curated id (`skill-…`) |
| title | string | yes | |
| purpose | string | yes | |
| situations | string[] | yes | NL phrases for discover ranking |
| framework_refs | object[] | **yes** | `{path, heading?, manifest_id?}` — reject if empty |
| evidence_only | bool | yes | Must be `true` |
| inputs / outputs / prerequisites | string[] | no | Documentary (unchanged) |
| steps | string[] | **yes for Domain ship set** | Numbered guidance; one objective per step |
| implements_user_spec_slice | string | **yes for ship set** | Short PRIMARY slice this skill implements |
| template_ref | string | no | Optional path under `framework/templates/` or assistant docs |
| required_tools | string[] | yes (may be **empty**) | Empty ⇒ offline-valid; names ⊆ allowlist |
| optional_tools | string[] | yes (may be empty) | Names ⊆ allowlist |
| forbidden_tools | string[] | yes (may be empty) | Names ⊆ allowlist or documented deny list |
| success_outcome | string | **yes for ship set** | What “done” looks like |
| success_trajectory | string | **yes for ship set** | Expected skill/tool order / checks |
| recovery | object[] or string | **yes for ship set** | Failure → fix entries (table or structured list) |
| export_path | string | no | Relative path under `data/catalogue/skills/<id>/` when compiled |

### Validation rules

1. `005` rules unchanged: refs required; each ref needs `path` or `manifest_id`; `evidence_only` must be true.
2. Tool names in required/optional/forbidden MUST appear in the capability/MCP tool allowlist (research D5) or validation fails with `invalid_skill_tools`.
3. Domain ship-set loader/CI: non-empty `steps`, `implements_user_spec_slice`, `success_outcome`, `success_trajectory`, and `recovery`.
4. Discover never fabricates ids; returns ⊆ curated valid set; new fields pass through in serialization.
5. Backward compatibility: missing new fields on legacy entries → load may succeed for non-ship validation but **fail ship-set gate** until upgraded.

## RunMode (documentary enum)

| Value | Meaning |
|-------|---------|
| `mcp` | discover → follow steps → call listed tools when available |
| `no_tools` | steps + framework_refs as checklist only |
| `symbiosis` | skill owns procedure/eval; MCP owns retrieval + validated outputs |

Not stored per skill; all ship-set skills MUST support `no_tools` (empty required_tools) and document MCP/symbiosis via optional_tools.

## SkillExportPackage

| Field | Notes |
|-------|-------|
| skill_id | Matches `SkillEntry.id` |
| root | `assistant/data/catalogue/skills/<id>/` |
| skill_md | Thin `SKILL.md` compiled from entry |
| reference/ | Tool policy, symbiosis note, pointer list to framework paths (not copied framework bodies as SoT) |
| evaluations/ | Optional trajectory snippets for that skill |
| scripts/ | Optional helpers (no requirement for v1) |

**Invariant**: Export content MUST match curated entry (purpose, steps, tool policy, refs). Drift ⇒ CI fail or regenerate.

## TrajectoryEvalCase

| Field | Notes |
|-------|-------|
| id | Fixture id |
| situation | NL input |
| expected_skill_ids | Ordered or set of curated ids |
| expected_required_tools | Often `[]` |
| expected_optional_tools_subset | Optional |
| negative | If true, expect discover miss / refuse fabricate |

## McpReadOnlyEvalCase

| Field | Notes |
|-------|-------|
| id | Fixture id |
| question | Independent, read-only, stable |
| answer | Verifiable string/schema compare |
| tools_needed | Subset of existing Lemo tools |

## ClientInvokeHandoff (doc entity)

Maps: missing refs → refuse; required tool unavailable → refuse; empty required → allow steps-only micro-flow; optional tools → use when healthy. Owned as docs in 012; behaviour in `011` US3.

## Relationships

- SkillEntry **implements** a User Spec slice (string / template_ref) — not a DB FK.
- SkillEntry **optionally uses** MCP tools by name.
- SkillExportPackage **derived from** SkillEntry.
- Eval cases **assert** discover/validate/export behaviour.

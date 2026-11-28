# Contract: Catalogue and Skills (005)

## Ports

```text
CataloguePort.get(id) -> CatalogueConcept | NotFound
CataloguePort.browse(filter?) -> list[CatalogueConcept]
CataloguePort.related(id) -> list[Relationship]
CataloguePort.rebuild(*, framework_root, inspection_dir) -> RebuildReport

SkillsPort.get(id) -> SkillEntry | NotFound
SkillsPort.list() -> list[SkillEntry]
SkillsPort.discover(situation_nl, *, top_k=5) -> list[SkillEntry]
SkillsPort.validate(entry) -> ValidationResult
SkillsPort.load_catalogue(path) -> list[SkillEntry]  # rejects invalid
```

## MCP surface (extend 004 registry)

| Kind | Name | Notes |
|------|------|-------|
| tool | `catalogue_browse` | filter optional |
| tool | `catalogue_get_related` | includes provenance |
| tool | `skills_discover` | curated only |
| resource | `lemo://catalogue/{id}` | concept JSON |
| prompt | `discover_skills_for_situation` | no invent-framework instructions |

Existing v0 tools (`health`, `search_framework`, `explain_topic`) remain. Capability catalogue + `catalogue_match` MUST include new tools when live.

## Normative rules

1. `provenance=inferred` ⇒ `label_for_ui` contains “inferred” (case-insensitive).
2. SkillEntry with empty `framework_refs` ⇒ validation error; never returned from discover.
3. Skills are **curated** under `assistant/data/catalogue/`; discover ranks curated entries only (clarify 2026-11-27).
4. Concepts/relationships **rebuild** from MANIFEST + `002`; do not invent (clarify 2026-11-27).
5. No first-class Workflow API in v1 (optional `SkillEntry.steps` only).
6. Extend `docs/mcp-capability-catalogue.md` when tools go live.
7. §4.4 v1: no maintainer approval gate for inferred edges.
8. Domain MUST NOT import MCP SDK types.

## Docs

- `assistant/docs/skills-catalogue.md` (§4.4 v1 policy)
- Update OPEN-QUESTIONS for 4.x / 7.x at ship

## Seed policy (clarify 2026-11-27)

| Artifact | Policy |
|----------|--------|
| `concepts.json` / `relationships.json` | Rebuild from MANIFEST + inspection/inventory |
| `skills.json` | Curated; each entry validated |
| Missing `002` when rebuild required | `seed_blocked` / empty with reason |

## Error codes (structured)

| code | When |
|------|------|
| `not_found` | Unknown catalogue/skill id |
| `invalid_skill` | Missing `framework_refs` or failed validate |
| `seed_blocked` | `002` artifacts missing and concept rebuild required |
| `inferred_unlabelled` | Programming error — fail tests |
| `catalogue_mismatch` | MCP tool registry ≠ capability catalogue (from 004) |

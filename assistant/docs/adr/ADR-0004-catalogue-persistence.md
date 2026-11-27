# ADR-0004: Catalogue persistence and concept typing

**Status:** Accepted  
**Date:** 2026-11-27  
**Speckit:** `005-catalogue-skills` · AWP **5.1–5.4**

## Context

Phase 4 needs a browsable knowledge catalogue and curated skills without inventing
framework content. Clarify (2026-11-27) locked curated skills, JSON primary store,
MANIFEST/`002` rebuild for concepts/relationships, dual `type`+`manifest_kind`,
and deferred Workflow.

## Decision

| Concern | Choice |
|---------|--------|
| Concepts / relationships | Rebuild from `framework/MANIFEST.json` + Speckit `002` inspection/inventory |
| Skills | Curated `assistant/data/catalogue/skills.json` only; mandatory `framework_refs` |
| Primary store | JSON under `assistant/data/catalogue/` (`concepts.json`, `relationships.json`, `skills.json`) |
| SQLite | Optional query mirror later — **not** used for catalogue v1 |
| Concept typing | Store both mapped `type` and raw `manifest_kind` (research kind→type table) |
| Inferred edges | Allowed when evidenced; `provenance=inferred` + UI label; **no** maintainer gate in v1 (OQ 4.4) |
| Workflow | Deferred; optional `SkillEntry.steps` only |
| MCP | `catalogue_browse`, `catalogue_get_related`, `skills_discover` + `lemo://catalogue/{id}` + `discover_skills_for_situation` |

## Consequences

- SC-001–SC-003 enforceable via rebuild + browse/related + skills tests.
- SC-004 docs: `docs/skills-catalogue.md` §4.4 v1.
- Diffable CI artefacts; Markdown/MANIFEST remain SoT; no writes under `framework/`.
- OQ 4.x / 7.x advanced to provisional with ship evidence; optional SQLite mirror remains open for later ADR if introduced.

## Alternatives considered

- Auto-extract skills from MANIFEST — rejected (fabricate risk).
- SQLite-primary catalogue — deferred (prefer diffable JSON for v1).
- First-class Workflow entity — deferred (clarify).

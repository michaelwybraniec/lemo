# Research: Framework Inspection (002)

**Date**: 2026-11-27 (refreshed after clarify)  
**Canonical design:** `assistant/base.md` (§3, §4, §21, §22 Phase 1)

## Decisions (clarify + locks)

| Decision | Choice | Rationale |
|----------|--------|-----------|
| Relationship model | **Mixed** (program Q1) | Document examples; do not re-decide |
| Phase 1 → Phase 2 gate | **Human accept report** before `003` / AWP `3.x` | Constitution human gate; FR-P1-007 |
| OQ / §20 updates | Notes/status yes; §20 tick only when fully evidenced | Avoid false closure (clarify B) |
| Implicit example bar | **Strict-useful** | Not MANIFEST parent / map-relations / explicit md-TOC; labelled inferred |
| Inventory for `003` | MD + **`tree.json` required** | Machine path list for ingest planning |
| Catalogue ID strategy | **Recommend hybrid**; alternatives candidates only unless human approves deviation | Protects `005` from silent strategy swap |

## Alternatives considered

| Topic | Alternatives | Rejected because |
|-------|--------------|------------------|
| Advance to `003` | SC-only auto-advance | Skips constitution human gate |
| §20 on report ship | Mass-tick all 3.x | False closure without evidence |
| Implicit bar | Loose narrative / only missing-MANIFEST | Too weak or too narrow for SC-002 |
| Inventory | MD-only or full dual JSON | MD-only weak for `003`; full dual overkill |
| ID strategy | Agent may replace hybrid | High rework into `005` |

## Preliminary observations (read-only; confirm in report)

### Structure

- `framework/` with README TOC, MANIFEST v2.1, parts 01–12, overview/, templates/, examples/
- ~67 MANIFEST `nodes` (`id`, `kind`, `label`, `path`, often `parent`)
- AWP 2.1 inventory: **69 files**; kinds: section 35, dimension 12, part 12, phase 7, overview 1
- `relationsFile` → `overview/framework-map.md`

### Explicit mechanisms (candidates)

| Mechanism | Location |
|-----------|----------|
| Parent hierarchy | `MANIFEST.json` `parent` |
| Phase→dimension map | `framework-map-relations` block |
| Markdown links / TOC | README + part READMEs |

### Implicit mechanisms (strict-useful)

Narrative cross-refs / conceptual overlap **without** MANIFEST parent, map-relations entry, or explicit markdown/TOC link — always labelled inferred/non-official.

## Out of scope for 002 research

Embedding models, chunking, MCP tool shapes — `003`/`004`.

# Implementation Plan: Knowledge Catalogue and Skills

**Branch**: `005-catalogue-skills` | **Date**: 2026-11-27 | **Spec**: [spec.md](./spec.md)

**Canonical design:** [`../../../base.md`](../../../base.md) (`assistant/base.md`)  
**Program:** [`../001-lemo-full-product/`](../001-lemo-full-product/) · **OQ:** [`../OPEN-QUESTIONS.md`](../OPEN-QUESTIONS.md) · **Chronology:** [`../SPECS.md`](../SPECS.md)  
**Execution:** Speckit defines; AWP ships (`5.1`–`5.4`).  
**Depends on:** `004-mcp-hex-core` (**shipped**) + `002` inspection (**shipped**)  
**Design sections:** §4, §7 · **FRs:** FR-014–FR-015, FR-023 · **Clarify:** session 2026-11-27 (5 locks)

## Summary

Rebuild a navigable knowledge catalogue from MANIFEST + `002` artifacts (concepts/relationships with labelled inferred edges); ship a **curated** skills catalogue under `assistant/data/catalogue/` with mandatory `framework_refs`; expose MCP browse/related/discover on the existing `lemo/` hex core. Workflow entity deferred.

## Technical Context

**Language/Version**: Python 3.11+  
**Primary Dependencies**: Existing `lemo` hex + MCP stdio (004); pytest; framework MANIFEST + `docs/framework-inspection.md` / inventory  
**Storage**:  
- Primary derived: `assistant/data/catalogue/{concepts,relationships,skills}.json`  
- Optional: SQLite query mirror (ADR at ship if used)  
- Framework Markdown + MANIFEST remain SoT  
**Testing**: pytest; inferred-label asserts; skill validation rejects empty refs; catalogue rebuild smoke; extend MCP catalogue registry tests  
**Target Platform**: Local MCP stdio (extend live tool registry from 004)  
**Project Type**: Hexagonal modular monolith under `assistant/src/lemo/`  
**Constraints**: assistant-only writes; framework RO; presentation untouched; no invented skills/concepts; MCP inbound only; tools → use cases  
**Deferred**: first-class Workflow; maintainer gate for inferred; full OQ 7.x skill-field polish beyond scaffold; SQLite mirror unless needed

## Constitution Check

| Gate | Pre-design | Post-design |
|------|------------|-------------|
| Assistant-scoped paths | PASS | PASS — `data/catalogue/`, docs, `lemo/` only |
| Framework/presentation isolation | PASS | PASS — rebuild reads MANIFEST RO |
| Framework authority / abstain | PASS | PASS — skills require `framework_refs`; no fabricate |
| Hexagonal modular monolith | PASS | PASS — catalogue/skills under `lemo/` + mcp_stdio |
| Speckit define / AWP ship | PASS | PASS — AWP `5.1`–`5.4` |

## Project Structure

### Documentation (this feature)

```text
specs/005-catalogue-skills/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/catalogue-and-skills.md
├── checklists/requirements.md
├── design-source/
├── spec.md
└── tasks.md
```

### Source / deliverables (at ship)

```text
assistant/src/lemo/
  domain/catalogue/          # CatalogueConcept, Relationship, SkillEntry models
  application/catalogue/     # rebuild, browse, related
  application/skills/        # load/validate curated skills, discover
  ports/                     # CataloguePort, SkillsPort
  adapters/
    catalogue_json/          # read/write data/catalogue/*.json
    mcp_stdio/               # + catalogue_* / skills_discover tools, resource, prompt
  main.py                    # wire new use cases
assistant/data/catalogue/
  concepts.json              # rebuilt
  relationships.json         # rebuilt
  skills.json                # curated
assistant/docs/skills-catalogue.md
assistant/docs/mcp-capability-catalogue.md   # extend live registry
assistant/tests/catalogue/   # rebuild, related labels
assistant/tests/skills/      # validate + discover
```

## Complexity Tracking

None unjustified. Dual path (rebuild concepts vs curated skills) is intentional (clarify).

## Approach (post-clarify)

1. Confirm `002`/`004` present; scaffold `lemo` catalogue/skills packages + `data/catalogue/`.
2. Rebuild `concepts.json` / `relationships.json` from MANIFEST + inspection/inventory; map `manifest_kind` → `type`; emit inferred edges only when evidenced + labelled.
3. Author curated `skills.json` with mandatory `framework_refs`; validate on load; `skills_discover` ranks curated entries via retrieval/situation match (no fabricate).
4. MCP: `catalogue_browse`, `catalogue_get_related`, `skills_discover`, `lemo://catalogue/{id}`, prompt `discover_skills_for_situation`; extend registry/catalogue match CI.
5. Docs: `skills-catalogue.md` (§4.4 v1); update OPEN-QUESTIONS 4.x/7.x; ADR for persistence/type map if needed; handoff to `006`.

## Speckit ↔ AWP map

| Speckit | AWP |
|---------|-----|
| T004–T008, T010–T013 | **5.1** scaffold + rebuild concepts/relationships |
| T020–T024 | **5.2** browse/related + MCP + labels |
| T030–T034 | **5.3** curated skills + discover + MCP |
| T040–T046 | **5.4** docs, OQ, SC, handoff |
| Parent | **5.0** |

## Ship gates

- [ ] Browse/related on real rebuilt inventory (SC-001)
- [ ] Inferred edges labelled in MCP/docs (SC-002)
- [ ] Skills without `framework_refs` rejected; discover ⊆ curated (SC-003)
- [ ] `skills-catalogue.md` + §4.4 v1 (SC-004)
- [ ] OPEN-QUESTIONS 4.x/7.x; no framework/presentation writes (SC-005)
- [ ] MCP capability catalogue / registry includes new tools

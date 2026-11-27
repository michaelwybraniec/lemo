# Implementation Plan: Capabilities and Deliverables

**Branch**: `006-capabilities-deliverables` | **Date**: 2026-11-27 | **Spec**: [spec.md](./spec.md)

**Canonical design:** [`../../../base.md`](../../../base.md) (`assistant/base.md`)  
**Program:** [`../001-lemo-full-product/`](../001-lemo-full-product/) · **OQ:** [`../OPEN-QUESTIONS.md`](../OPEN-QUESTIONS.md) · **Chronology:** [`../SPECS.md`](../SPECS.md)  
**Execution:** Speckit defines; AWP ships (`6.1`–`6.4`).  
**Depends on:** `005-catalogue-skills` (**shipped**) + `002` inspection (**shipped**)  
**Design sections:** §8, §9 · **FRs:** FR-024–FR-028, FR-006–FR-007, FR-025, FR-041–FR-042 · **Clarify:** session 2026-11-27 (5 locks)

## Summary

Evidence-gated application capabilities via a **curated JSON** matrix; generate **GapAnalysisReport only** end-to-end (JSON Schema + Markdown/Mermaid); MCP `generate_deliverable` / `validate_deliverable` / `capability_list`; append-only `outputs/INDEX.json` + `lemo://outputs/index`. Never maintain external PM systems; never write under `framework/` / `presentation/`.

## Technical Context

**Language/Version**: Python 3.11+  
**Primary Dependencies**: Existing `lemo` hex + MCP stdio (004/005); `jsonschema`; pytest (+ pytest-cov gate)  
**Storage**:  
- Curated: `assistant/data/capabilities/matrix.json` (SoT for enable/refuse)  
- Schemas: `assistant/schemas/deliverables/*.schema.json`  
- Exports: `assistant/outputs/{type}/{id}.{json,md}` + append-only `INDEX.json`  
- Optional: SQLite `deliverable_record` mirror (files remain canonical)  
**Testing**: pytest; matrix refuse tests; GapAnalysis schema round-trip; INDEX append; MCP registry match for new tools; RO framework attest  
**Target Platform**: Local MCP stdio (extend live `TOOL_REGISTRY` / `IMPLEMENTED_TOOLS`)  
**Project Type**: Hexagonal modular monolith under `assistant/src/lemo/`  
**Constraints**: assistant-only writes; framework RO; presentation untouched; no invent; MCP inbound only; tools → use cases; sensitivity field required (isolation → `007`)  
**Deferred**: AssessmentReport / ActionPlan E2E; confidential path isolation; INDEX prune; external PM write-back (resolved never)

## Constitution Check

| Gate | Pre-design | Post-design |
|------|------------|-------------|
| Assistant-scoped paths | PASS | PASS — `data/capabilities/`, `schemas/`, `outputs/`, `lemo/` only |
| Framework/presentation isolation | PASS | PASS — export path guard; refuse forbidden roots |
| Framework authority / abstain | PASS | PASS — matrix evidence refs; grounding check separate from schema |
| Hexagonal modular monolith | PASS | PASS — capabilities/deliverables under `lemo/` + mcp_stdio |
| Speckit define / AWP ship | PASS | PASS — AWP `6.1`–`6.4` |

## Project Structure

### Documentation (this feature)

```text
specs/006-capabilities-deliverables/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/deliverables-jsonschema.md
├── checklists/requirements.md
├── design-source/
├── spec.md
└── tasks.md
```

### Source / deliverables (at ship)

```text
assistant/src/lemo/
  domain/deliverables/       # Deliverable, GapAnalysis body, ValidationResult, IndexEntry
  domain/capabilities/       # CapabilityDescriptor
  application/capabilities/  # load matrix, list/refuse
  application/deliverables/  # generate, validate, render, index append
  ports/                     # CapabilityPort, DeliverablePort
  adapters/
    capabilities_json/       # read curated matrix.json
    outputs_fs/              # write exports + INDEX (append-only)
    mcp_stdio/               # + generate_deliverable, validate_deliverable, capability_list
                             # + lemo://outputs/index
  main.py                    # wire use cases
assistant/data/capabilities/
  matrix.json                # curated enable/refuse
assistant/schemas/deliverables/
  gap_analysis.schema.json   # E2E
  assessment.schema.json     # stub (optional)
  action_plan.schema.json    # stub (optional)
assistant/outputs/           # gitignored exports + INDEX.json
assistant/docs/capability-matrix.md
assistant/docs/mcp-capability-catalogue.md   # extend live registry
assistant/docs/adr/ADR-0005-initial-deliverable-types.md
assistant/tests/capabilities/
assistant/tests/deliverables/
```

## Complexity Tracking

None unjustified. Curated matrix + GapAnalysis-only E2E is intentional (clarify). Stub schemas for other types are optional and must not imply E2E enablement.

## Approach (post-clarify)

1. Confirm `005` shipped; scaffold `lemo` capabilities/deliverables packages + `data/capabilities/` + `outputs/` gitignore.
2. Author curated `matrix.json` (+ human `docs/capability-matrix.md`) from 002/005 evidence; `capability_list` returns enabled only; refuse disabled with structured codes.
3. Implement GapAnalysisReport generate/validate/render (JSON + MD/Mermaid); structural vs grounding checks reported separately; Assessment/ActionPlan refuse or stub-only.
4. MCP: `generate_deliverable(type, …)`, `validate_deliverable`, `capability_list`, resource `lemo://outputs/index`; extend registry/catalogue_match CI.
5. Append-only INDEX update after successful export; ADR-0005; OPEN-QUESTIONS 8.x/9.x; handoff to `007`.

## Speckit ↔ AWP map

| Speckit | AWP |
|---------|-----|
| T004–T008, T010–T014 | **6.1** scaffold + curated matrix + GapAnalysis schema |
| T020–T025 | **6.2** generate/validate/render GapAnalysis |
| T030–T035 | **6.3** MCP tools + registry + export path guard |
| T040–T047 | **6.4** INDEX append-only, docs, OQ, ADR-0005, handoff |
| Parent | **6.0** |

See `tasks.md` for full checklist (refreshed post-clarify 2026-11-27).

## Ship gates

- [ ] Unsupported capability / type refused structurally
- [ ] GapAnalysisReport E2E (schema + MD; sources/provenance)
- [ ] INDEX append-only + `lemo://outputs/index`
- [ ] Export never touches `framework/` / `presentation/`
- [ ] ADR-0005 + OPEN-QUESTIONS 8.x/9.x updated

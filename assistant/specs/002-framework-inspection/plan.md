# Implementation Plan: Framework Inspection

**Branch**: `002-framework-inspection` | **Date**: 2026-11-27 | **Spec**: [spec.md](./spec.md)

**Input**: Feature specification from `specs/002-framework-inspection/spec.md` (clarify session 2026-11-27 complete)  
**Canonical design:** [`../../../base.md`](../../../base.md) (`assistant/base.md`) — also [design-source/base.md](./design-source/base.md).  
**Program:** [`../001-lemo-full-product/plan.md`](../001-lemo-full-product/plan.md)  
**Execution:** Speckit defines; **AWP ships** (`awp next`). Do not dual-execute Speckit implement.  
**Speckit ↔ AWP map:** [tasks.md](./tasks.md)

## Summary

Phase 1 inspects monorepo `framework/` **read-only** and writes findings only under `assistant/` (primarily `assistant/docs/`). Document structure, metadata, cross-references; classify relationship evidence **explicit / implicit / mixed** (model locked: mixed). Recommend **hybrid** catalogue/ID strategy for later phases. No RAG/MCP application code in this feature.

**Clarify locks (must follow):**
- Human acceptance of `framework-inspection.md` before Speckit `003` / AWP `3.x` (FR-P1-007 / SC-006)
- OPEN-QUESTIONS notes from observations; `base.md` §20 ticks only when fully evidenced
- Implicit examples = **strict-useful** (not MANIFEST parent / map-relations / explicit md-TOC link)
- Inventory handoff **requires** `tree.json` + markdown summaries
- Hybrid ID strategy remains the recommendation unless human approves a deviation

## Technical Context

**Language/Version**: Markdown + JSON analysis; optional small Python/shell helpers under `assistant/scripts/` (read-only toward `framework/`)

**Primary Dependencies**: `framework/MANIFEST.json`, `framework/README.md`, `framework/overview/framework-map.md` (`framework-map-relations`)

**Storage**: Documentation artifacts under `assistant/docs/` (no Chroma/SQLite in 002)

**Testing**: SC-001–SC-006 + checklist; spot-check paths; `git` clean for `framework/` / `presentation/`

**Target Platform**: Local repo inspection (dev machine)

**Project Type**: Documentation / analysis deliverable for Lemo

**Performance Goals**: N/A (offline inspection)

**Constraints**:
- Zero writes to `framework/` or `presentation/`
- All outputs under `assistant/`
- Do not shorten or replace `assistant/base.md`
- Do not invent framework edges
- Do not advance to `003` without human report acceptance

**Scale/Scope**: Full `framework/` tree (~67 MANIFEST nodes; 69 files inventoried in AWP 2.1)

**Unknowns**: None blocking — clarify session resolved acceptance, OQ ticks, implicit bar, inventory requirements, ID-strategy deviation gate.

## Constitution Check

| Gate | Status |
|------|--------|
| Assistant-scoped delivery | PASS — findings under `assistant/docs/` |
| Framework / presentation isolation | PASS — read-only inspection |
| Framework authority | PASS — report cites sources; inferred labelled |
| Mixed relationships | PASS — document examples; do not reopen model |
| Hexagonal monolith | N/A this phase (no app code) |
| Speckit define / AWP ship | PASS |
| Human gate after Phase 1 | PASS — FR-P1-007 / SC-006 encoded |

**Post-design re-check**: PASS — plan artifacts under `specs/002-…`; deliverables planned only under `assistant/docs/` (+ optional `assistant/scripts/`).

## Project Structure

### Documentation (this feature)

```text
specs/002-framework-inspection/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   └── inspection-report.md
├── checklists/
├── design-source/
├── spec.md
└── tasks.md
```

### Deliverables (assistant tree — AWP execution)

```text
assistant/
├── base.md                          # referenced, not rewritten as the report
├── docs/
│   ├── framework-inspection.md      # primary report (SC-001–SC-006)
│   └── framework-inventory/
│       ├── tree.json                # REQUIRED for 003 handoff
│       ├── tree.txt                 # REQUIRED human listing
│       ├── manifest-summary.md      # REQUIRED
│       └── relationship-samples.md  # REQUIRED
└── scripts/                         # optional read-only inventory helpers
```

**Structure Decision**: Human-readable report + required inventory sidecars (MD + `tree.json`). No Chroma/SQLite yet (`003`+).

## Complexity Tracking

None.

## Approach

1. Inventory `framework/` (AWP **2.1** / T004–T006) — **done**: tree.txt/json, manifest-summary, relationship-samples.
2. Draft report skeleton (AWP **2.2** / T007): scope/method, tree/MANIFEST summary.
3. Explicit relationships ≥3 examples, ≥2 mechanisms (AWP **2.3** / T008).
4. Implicit relationships ≥3 **strict-useful** examples (AWP **2.4** / T009).
5. State **mixed** + hybrid ID recommendation; alternatives as candidates only (AWP **2.5** / T010–T011).
6. Attestation + handoffs to `003`/`005`; verify no framework/presentation diffs (AWP **2.6** / T012–T013).
7. Checklist + OPEN-QUESTIONS notes; **human accept**; then close Phase 1 / advance feature.json (AWP **2.7** / T014–T017).

# Framework inspection report (Lemo Phase 1)

**Status:** Draft skeleton (AWP 2.2 / Speckit `002` T007) — sections 3–10 placeholders  
**Date:** 2026-11-27  
**Framework root:** `framework/` (monorepo checkout)  
**Canonical design:** [`../base.md`](../base.md) (`assistant/base.md`)  
**Spec:** `assistant/specs/002-framework-inspection/`

> This report does **not** claim that RAG, MCP, catalogue productisation, skills, deliverables, or packaging (`003`–`007`) are implemented. Phase 1 = inspection only.

---

## 1. Scope and method

| Item | Value |
|------|--------|
| Scope | Read-only inspection of monorepo `framework/` for Lemo Phase 1 |
| Method | Inventory from README TOC + full file walk; parse `MANIFEST.json`; copy `framework-map-relations` evidence; draft this report under `assistant/docs/` only |
| Tools | Manual/agent analysis; optional scripts under `assistant/scripts/` (none required for this skeleton) |
| Writes | **Forbidden** under `framework/` and `presentation/`; outputs only under `assistant/` |
| Relationship model | Locked **mixed** (`base.md` §21 / §19) — this report documents examples; it does not reopen the model |

### Inventory inputs (already produced — AWP 2.1)

| Artifact | Path |
|----------|------|
| Tree (human) | [`framework-inventory/tree.txt`](./framework-inventory/tree.txt) |
| Tree (machine) | [`framework-inventory/tree.json`](./framework-inventory/tree.json) |
| MANIFEST summary | [`framework-inventory/manifest-summary.md`](./framework-inventory/manifest-summary.md) |
| Relationship samples | [`framework-inventory/relationship-samples.md`](./framework-inventory/relationship-samples.md) |

---

## 2. Tree / MANIFEST summary

| Metric | Value |
|--------|------:|
| MANIFEST version | 2.1 |
| MANIFEST node count | 67 |
| Nodes with `parent` | 51 |
| Root / no-parent ids | 16 (`overview`, `part-01`, `part-02`, `part-03`, `part-04`, `part-05`, `part-06`, `part-07`, `part-08`, `part-09`, `part-10`, `part-11`…) |
| Files walked (`tree.json`) | 69 |

### Kind counts

| kind | count |
|------|------:|
| `section` | 35 |
| `dimension` | 12 |
| `part` | 12 |
| `phase` | 7 |
| `overview` | 1 |

### Notes for later sections

- Explicit hierarchy is strong via MANIFEST `parent` and `relationsFile` → `overview/framework-map.md`.
- Full id/parent table: see [`framework-inventory/manifest-summary.md`](./framework-inventory/manifest-summary.md).
- Sample paths (spot-check): `framework/MANIFEST.json`, `framework/overview/framework-map.md`, `framework/part-01-strategic-foundation/README.md`.

---

## 3. Explicit relationships

_Placeholder — AWP 2.3 / Speckit T008._  

MUST include ≥3 concrete path examples and ≥2 mechanisms (e.g. MANIFEST `parent`, `framework-map-relations`, markdown/TOC links).

---

## 4. Implicit relationships

_Placeholder — AWP 2.4 / Speckit T009._  

MUST include ≥3 **strict-useful** examples (not MANIFEST parent / map-relations / explicit md-TOC link); labelled inferred/non-official.

---

## 5. Overall classification

_Placeholder — AWP 2.5 / Speckit T010._  

MUST state **mixed** with rationale citing `assistant/base.md` §21 / §19.

---

## 6. Catalogue / ID strategy

_Placeholder — AWP 2.5 / Speckit T011._  

MUST **recommend hybrid** (MANIFEST id + section anchors); alternatives as candidates only unless human-approved deviation; inferred always labelled.

---

## 7. Deferred open questions

_Placeholder — AWP 2.7 / Speckit T017._  

List OQ ids still open; do not invent answers. Tracker: `assistant/specs/OPEN-QUESTIONS.md`.

---

## 8. Read-only attestation

_Placeholder — AWP 2.6 / Speckit T012._  

Statement + how verified (`git` for `framework/` / `presentation/`).

---

## 9. Handoffs

_Placeholder — AWP 2.6 / Speckit T012._  

- Speckit `003` (RAG / grounding) — …
- Speckit `005` (catalogue / skills) — …

---

## 10. Acceptance gate

_Placeholder — AWP 2.6 / Speckit T013._  

**Human acceptance** of this report is required before Speckit `003` / AWP Phase 2 (`3.x`) may start (FR-P1-007 / SC-006). Meeting success criteria alone is not sufficient to advance.

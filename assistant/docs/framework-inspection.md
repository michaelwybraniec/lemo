# Framework inspection report (Lemo Phase 1)

**Status:** Accepted (AWP Phase 1 / Speckit `002` complete)  
**Date:** 2026-11-27  
**Accepted:** 2026-11-27 (human — chat confirmation)  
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

### Concrete paths cited (SC-001 ≥10)

| # | Path |
|---|------|
| 1 | `framework/MANIFEST.json` |
| 2 | `framework/README.md` |
| 3 | `framework/overview/framework-map.md` |
| 4 | `framework/overview/when-to-reach.md` |
| 5 | `framework/overview/role-paths.md` |
| 6 | `framework/templates/README.md` |
| 7 | `framework/examples/one-change-through-agentic-sdlc.md` |
| 8 | `framework/part-01-strategic-foundation/README.md` |
| 9 | `framework/part-01-strategic-foundation/01-executive-summary.md` |
| 10 | `framework/part-01-strategic-foundation/02-strategic-vision.md` |
| 11 | `framework/part-01-strategic-foundation/03-foundational-principles.md` |
| 12 | `framework/part-02-organizational-and-management/dimensions/01-people-growth-performance.md` |
| 13 | `framework/part-03-engineering-operating-model/07-agentic-sdlc.md` |
| 14 | `framework/part-04-ai-agent-strategy/09-standard-agent-definition.md` |

Spot-check: these paths exist under the monorepo `framework/` tree (see inventory).

---

## 3. Explicit relationships

Mechanisms observed (≥2): **MANIFEST `parent`**, **`framework-map-relations`**, **markdown/TOC links**.

| # | Mechanism | From | To / evidence |
|---|-----------|------|----------------|
| E1 | `manifest_parent` | `framework/MANIFEST.json` node `framework-map` | `parent`: `overview` → path `overview/framework-map.md` |
| E2 | `manifest_parent` | `framework/MANIFEST.json` node `dim-01` | `parent`: `sec-04` → `part-02-…/dimensions/01-people-growth-performance.md` |
| E3 | `framework_map_relations` | `framework/overview/framework-map.md` block | Phase `1: 4, 7, 8, 10, 12` (phase→dimension numbers); full copy in [`framework-inventory/relationship-samples.md`](./framework-inventory/relationship-samples.md) |
| E4 | `markdown_link` / TOC | `framework/part-01-strategic-foundation/README.md` | Links to `./01-executive-summary.md`, `./02-strategic-vision.md`, `./03-foundational-principles.md` |
| E5 | `markdown_link` / TOC | `framework/README.md` Table of Contents | Links into `overview/`, parts, `templates/`, `examples/` |

These are **official / explicit** navigational or structural edges encoded in maintained artifacts.

---

## 4. Implicit relationships

**Strict-useful** examples only: useful for catalogue/navigation, **not** encoded as MANIFEST `parent`, `framework-map-relations`, or an explicit markdown/TOC link on the citing line. All labelled **inferred / non-official**.

| # | Label | From path | Narrative evidence (paraphrase + cite) | Why not explicit |
|---|-------|-----------|------------------------------------------|------------------|
| I1 | **inferred** | `framework/part-01-strategic-foundation/02-strategic-vision.md` | Prose “See Part IV §9.7” tying 10x capacity / jobs packaging to Part IV agent content | No markdown link on that line; not a MANIFEST parent edge; not a map-relations row |
| I2 | **inferred** | `framework/part-03-engineering-operating-model/07-agentic-sdlc.md` | Closing “Cross-links: Dimension 5 · 7 · 8 · Part IV §9 · Part V …” | Prose cross-link list without `](…)` targets on that line |
| I3 | **inferred** | `framework/part-04-ai-agent-strategy/09-standard-agent-definition.md` | “Product / delivery contracts still start from a **User Spec** … see Part III §7” | Narrative pointer to Agentic SDLC / User Spec; not MANIFEST parent or map-relations entry |

Do **not** treat I1–I3 as official framework edges unless later validated/maintained.

---

## 5. Overall classification

**Classification: mixed.**

Rationale (locked product decision; inspection documents examples only):

- **Explicit** structure is substantial: MANIFEST hierarchy (`parent`), dedicated `framework-map-relations`, and README/part TOC markdown links (§3).
- **Implicit** narrative cross-references also appear in body text without machine edges (§4), useful for discovery but **not** official unless labelled and validated.
- Per `assistant/base.md` §21 / §19 and program clarification Q1, Lemo MUST treat relationships as **mixed** and MUST label inferred links — this report does not reopen that decision.

---

## 6. Catalogue / ID strategy

**Recommendation (Phase 1): hybrid**

| Layer | ID | Use |
|-------|-----|-----|
| Primary | MANIFEST `id` (e.g. `dim-01`, `part-03`) | Stable node identity for catalogue concepts that map to MANIFEST |
| Secondary | Section / heading anchors within `path` | Finer-grained passages not represented as MANIFEST nodes |
| Edges | Explicit from MANIFEST/map/links; inferred only if labelled | Never present inferred as official |

**Candidate alternatives** (not adopted without human approval): MANIFEST-id-only (misses heading-level concepts); path+slug-only (fragile on renames).

Inferred relationships always labelled **inferred / non-official**.

---

## 7. Deferred open questions

Tracker: [`../specs/OPEN-QUESTIONS.md`](../specs/OPEN-QUESTIONS.md). Question **text** remains in `assistant/base.md`.

| OQ cluster | After this inspection |
|------------|------------------------|
| 3.1–3.8 | **Notes updated** from observation (structure, MANIFEST, mixed evidence). Not mass-closed; §20 ticks only where fully evidenced |
| 4.1–4.3, 4.5–4.7 | Still need catalogue productisation (`005`); hybrid recommendation unblocks but does not finish |
| 4.4 | Remains provisional (no maintainer gate v1) |
| Other rows | Unchanged by Phase 1 |

Still open / provisional overall: most of §20 except already resolved rows (e.g. 5.5–5.6 abstain).

---

## 8. Read-only attestation

This Phase 1 work **read** `framework/` and did **not** modify `framework/` or `presentation/`.

**How verified:** `git diff` / `git status` for those trees show no edits attributable to inspection outputs (outputs live under `assistant/docs/` only). Re-run before Phase 1 close:

```bash
git status -- framework presentation
git diff --stat -- framework presentation
```

---

## 9. Handoffs

### Speckit `003` — RAG / grounding

- Use [`framework-inventory/tree.json`](./framework-inventory/tree.json) as the machine file list for ingest planning.
- Preserve path / heading / parent metadata; prefer MANIFEST ids where nodes exist.
- Respect mixed model: do not invent edges; citations must point at real paths.
- Grounding policy / embeddings are **out of scope** for this report.

### Speckit `005` — catalogue / skills

- Seed catalogue concepts from MANIFEST nodes + this hybrid ID recommendation.
- Import explicit edges from MANIFEST/`framework-map-relations`/TOC; add inferred only with labels (I1–I3 style).
- Do not enable skills that invent framework requirements.

---

## 10. Acceptance gate

**Human acceptance** of this report is required before Speckit `003` / AWP Phase 2 (`3.x`) may start (**FR-P1-007** / **SC-006**).

Meeting SC-001–SC-005 alone is **not** sufficient to advance `.specify/feature.json` to `003` or to start AWP `3.1`.

**Acceptance record:** **Accepted** 2026-11-27 (human confirmation in chat). Speckit `002` / AWP Phase 1 closed; `feature.json` may advance to `specs/003-rag-grounding`.

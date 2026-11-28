# Open questions tracker (`base.md` §20 + numbered OQs)

**Authority:** [`../base.md`](../base.md) — **question text** is canonical there. This file is a **status tracker only** (ownership + resolution state); it must not rewrite question wording.  
**Rule:** Tick `base.md` §20 only when evidence exists (or when a row is explicitly resolved in §19 / in-section). Update **Status** here when work advances.

Status values: `open` | `provisional` (default chosen; confirm at ship) | `blocked-on-002` | `resolved` | `wont-fix-now`

| OQ | Topic | Speckit | AWP | Status | Notes / provisional default |
|----|-------|---------|-----|--------|------------------------------|
| 1.1–1.4 | Vision scope, entry points, success, boundaries | `001` + `docs/product-ux.md` | 1.x / UX slice | provisional | Adjacent practices **only if framework covers**; primary entry = NL situation; success = grounded usable guidance + abstention honesty; boundaries = no external PM write-back, no inventing framework |
| 2.1–2.5 | First interaction, scope confirm, depth, saved contexts, multi-domain | `001`/`005`/`010`/`docs/product-ux.md` | after 005; **010 ships contexts** | provisional | First turn: interpret → propose scope → confirm; soft confirm (1–2 Qs max); adapt depth from ask; **Working Context profiles in scope for `010`** (durable local SQLite) + session history; multi-domain = union with labelled sources |
| 3.1–3.8 | Framework structure & relationships facts | `002` | 2.1–2.7 | provisional | **Phase 1 accepted 2026-11-27.** Evidence: `assistant/docs/framework-inspection.md` + inventory. Structure/MANIFEST/mixed examples documented; individual 3.x wording not mass-closed. |
| 4.1–4.3, 4.5–4.7 | Catalogue concepts, types, provenance, versions | `002` then `005` | 2.x → 5.x | provisional | **Shipped 2026-11-27 (AWP 5.1–5.2)** — rebuild + browse/related; hybrid ids; `type`+`manifest_kind`; JSON store (ADR-0004). Confirm further via longer eval / optional SQLite mirror. |
| 4.4 | Maintainer review of inferred links | `005` + `007` docs | 5.4 / 7.x | provisional | **v1 shipped** — inferred labelled; **no maintainer gate** (`docs/skills-catalogue.md` §4.4). Optional review workflow later (`007`). |
| 5.1–5.4 | Evidence threshold, conflicts, synthesis labels, citations | `003` | 3.2–3.3 | provisional | Encoded in GroundingPort; covered=all material aspects (clarify). Confirm further via longer eval. |
| 5.5–5.6 | Outside framework / general mode | `003` | 3.2 | **resolved** | Always abstain; no general-knowledge mode — also marked resolved in `base.md` §5 and §20 |
| §21 | Relationship model | `002` | 2.x | **resolved (model)** | Mixed locked; Phase 1 inspects examples only (base.md §21 rewritten) |
| 6.1–6.8 | Embeddings, keyword, chunking, filters, rerank, reindex, eval, evidence shape | `003` | 3.1–3.3 | provisional | **6.1–6.2 confirmed by eval + ADR-0001** (hashing-bow-v0 default / MiniLM preferred; FTS5; RRF). 6.3–6.8 remain provisional defaults in research. |
| 7.1–7.8 | Skills catalogue format & discovery | `005` + `012` | 5.3–5.4 / 12.x | provisional | **Shipped 2026-11-27 (AWP 5.3–5.4)** — curated `skills.json` + `skills_discover`; Workflow deferred. **OQ 7.6 (012):** skill = instruction/resource package + discover — **not** MCP tool-per-skill / no `run_skill` (ADR-0008; `skills-catalogue.md`). Confirm coverage growth in later eval. |
| 8.1–8.9 | Application capabilities selection | `006` | 6.1–6.4 | provisional | **Shipped 2026-11-27 (AWP 6.1–6.4)** — curated `matrix.json` + `capability_list`; only GapAnalysis enabled; Assessment/RACI/ActionPlan disabled with refuse. Confirm unlocks via later evidence. |
| 8.2–8.5 | Assessment / gap evidence requirements | `006` | 6.1–6.2 | provisional | **Shipped stance** — refuse assess without criteria; gap generate requires matrix enable + `framework_refs` on items when retrieved. |
| 9.1–9.3 | Initial deliverable types | `006` | 6.1–6.4 | provisional | **Shipped 2026-11-27** — GapAnalysis E2E only; ADR-0005. |
| 9.2–9.4 | Shared fields + JSON Schemas | `006` | 6.1 | provisional | **Shipped** — shared fields + `gap_analysis.schema.json` (+ stubs for deferred types). |
| 9.5–9.11 | Human formats + agent export discovery | `006` | 6.2–6.4 | provisional | **Shipped** — MD/Mermaid render; append-only INDEX + `lemo://outputs/index`. |
| 9.12 | External backlog / PM write-back boundary | `006` | 6.2–6.3 | **resolved (policy)** | Generation + export only; no external backlog/PM maintenance — locked in §19 + ADR-0005 |
| 10.1–10.4 | MCP tools/resources/prompts/templates | `004` (+`005`/`006` extend) | 4.x → 6.x | provisional | **v0 + 005/006 extend 2026-11-27** — +catalogue/skills + `capability_list` / `generate_deliverable` / `validate_deliverable` + `lemo://outputs/index`. |
| 10.5, 10.8 | Client compatibility | `004`/`007` | 4.2 / 7.4 | provisional | **Stdio protocol smoke 2026-11-27** (mcp SDK 2.3.0 ClientSession). Claude Desktop optional; full matrix in `007`. |
| 10.6 | Capability catalogue vs live server defs | `004` | 4.3 | provisional | **Confirmed by ship** — registry generator + CI + health `catalogue_match` (SC-004). |
| 10.7 | MCP vs local exported files for agents | `004`/`006` | 4.3 / 6.3–6.4 | provisional | **Confirmed by ship** — interactive/live → MCP; durable → `outputs/` + INDEX / `lemo://outputs/index` |
| 11.1–11.6 | Hex boundaries / ports / DI | `004` | 4.1 | provisional | **Confirmed by ship** — `lemo/` layout + ADR-0002 + domain import lint (SC-002). |
| 12.1–12.6 | SQLite records / retention | `004`/`007` | 4.1 / 7.3–7.5 | provisional | **App DB skeleton shipped**; retention default **keep-until-user-deletes** documented 2026-11-27 (`007`). |
| 13.1–13.7 | GitHub release / local update / conflicts | `007` | 7.3–7.5 | provisional | **Shipped 2026-11-27** — release **tags only**; never silent overwrite; ADR-0006. |
| 13.3–13.5 / 16.3–16.5 | Local customisation detection + conflict + visibility | `007` | 7.3 | provisional | **Shipped** — content-hash inventory + diagnostics `local_modifications` (no git required). |
| 14.1–14.9 | Docker + per-OS install | `007` | 7.1–7.2 | provisional | **Shipped** — Compose + native scripts; Desktop MCP **document-only**; OS matrix notes in `install.md`. |
| 15.1–15.7 | Permissions / sensitive data / local-LLM | `007` | 7.3–7.4 | provisional | **Shipped stance** — RO allowlist; confidential MCP **redact**; **15.6** local-LLM not required + cloud disclosure. |
| 16.1–16.7 | Diagnostics / health | `004` health + `007` full | 4.2 / 7.3 | provisional | **Shipped** — MCP `diagnostics` extends health with tag + local-mod + scrubbing. |
| 17.1–17.8 | Eval dataset / regression | `003` fixtures + `007` suite | 3.3 / 7.4 | provisional | **Shipped gate** — pytest seeded suite (retrieval/grounding/abstain/deliverable/security); human inferred review not required. |
| 18.1–18.6 | Human/agent docs | `005`/`007` | 5.4 / 7.4–7.5 | provisional | **Shipped packaging slice** — `install.md`, `security.md`, eval README + prior catalogue docs. |
| 22.1 | Speckit defines / AWP ships ownership | constitution + `001` + README | 1.x done | **resolved** | Speckit owns define artifacts; AWP owns ship backlog/tasks — no dual-execute |
| 22.2 | Hard path boundaries | constitution + all | all phases | **resolved** | Writes under `assistant/` only; `framework/` RO; `presentation/` untouched |
| 22.3 | Phase intent order | `SPECS.md` + AWP `2`–`7` | 2.0–7.5 | **resolved** | Outline only in base.md; detail in Speckit/AWP chronology |

## Completeness

Tracker must include every numbered OQ in `base.md` (1.x–18.x) plus resolved guardrail markers §21 / 22.1–22.3. Status here never invents new answers — only maps ownership.

## Living rule

When an OQ moves to `resolved`, also tick the matching line in `base.md` §20 in the same commit as the evidence (report, ADR, eval, or schema). Guardrail rows (22.x) do not require a §20 tick.

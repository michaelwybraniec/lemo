# Research: Capabilities and Deliverables (006)

**Date**: 2026-11-27 (post-clarify plan refresh)  
**Design:** `assistant/base.md` §8–§9 · **Depends:** `005` + `002` shipped

## Locked (pre-clarify)

- Generate/export only; **no** external backlog/PM maintenance (FR-025 / 9.12)
- JSON + schema canonical; Markdown/Mermaid human forms
- Framework-evidence only; refuse unsupported capabilities
- Structural validation ≠ grounding quality

## Clarify decisions (2026-11-27)

### Deliverable E2E scope

- **Decision:** GapAnalysisReport **only** end-to-end in 006 v1; AssessmentReport / ActionPlan = schema stubs and/or refuse-until-evidence.
- **Rationale:** SC-001 ≥1 type; highest value FR path; avoids building three generators before evidence gates mature.
- **Alternatives:** All three E2E; GapAnalysis + ActionPlan; GapAnalysis + Assessment.

### Capability matrix SoT

- **Decision:** Curated JSON under `assistant/data/capabilities/matrix.json` (human-authored enable/refuse + evidence refs).
- **Rationale:** Same discipline as curated skills; no auto-enable from retrieval noise; diffable CI artifact.
- **Alternatives:** Derive/rebuild from catalogue; Markdown SoT + JSON projection; hybrid auto-candidates.

### MCP generate surface

- **Decision:** Single tool `generate_deliverable(type, …)` plus `validate_deliverable` and `capability_list`.
- **Rationale:** Catalogue-reality / small registry; type validated against matrix/schemas.
- **Alternatives:** Per-type tools; generate via prompts only.

### Sensitivity / confidential

- **Decision:** Required `sensitivity` field; same `assistant/outputs/` tree in v1; stricter isolation deferred to `007`.
- **Rationale:** Unblocks GapAnalysis E2E; constitution separation can harden in packaging phase.
- **Alternatives:** Split dirs now; refuse confidential; MCP metadata-only for confidential.

### INDEX lifecycle

- **Decision:** Append-only full INDEX for every successful export; no auto-prune in v1.
- **Rationale:** SC-004 correctness; simplest agent discovery; prune later if needed.
- **Alternatives:** Rolling window; replace-by-type; session-scoped INDEX.

## Capability matrix (§8) — curated rows (candidates)

| Capability | Enable when | Refuse message |
|------------|-------------|----------------|
| Search/explain | always (003/004) | — |
| Situation→scope | retrieval works | abstain if no domains |
| Maturity assessment | matrix row + criteria evidence | “framework has no assessment criteria for X” |
| Gap analysis | matrix row + practices/criteria | same |
| Recommendations | matrix row + passages | abstain/partial |
| Roadmap / action plan | matrix row + planning evidence | refuse invented phases |
| RACI / responsibility | matrix row + roles | refuse |
| Process/SDLC description | matrix row + processes | refuse |
| Executive summary | derived from grounded content | — |
| Agentic adoption explore | matrix row + coverage | abstain |

## Formats

| Form | Path pattern |
|------|----------------|
| JSON | `assistant/outputs/{type}/{id}.json` |
| Markdown | `assistant/outputs/{type}/{id}.md` |
| Mermaid | embedded in MD or `.mmd` sibling |
| INDEX | `assistant/outputs/INDEX.json` (append-only) |

## Agent discovery (§9.11)

1. MCP resource `lemo://outputs/index` (mirrors INDEX)  
2. File INDEX.json — append-only  
3. Schemas under `assistant/schemas/deliverables/`

## ADR

`ADR-0005-initial-deliverable-types.md` at ship (ADR-0004 = catalogue persistence).

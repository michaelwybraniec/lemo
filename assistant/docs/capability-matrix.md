# Capability matrix (v1)

**Source of truth (curated):** `assistant/data/capabilities/matrix.json`  
**Runtime:** `lemo.application.capabilities.CapabilityService` · MCP `capability_list`  
**Design:** `assistant/base.md` §8 · Speckit `006-capabilities-deliverables` · ADR-0005

Capabilities are **never auto-enabled**. Only rows with `enabled: true` and
framework evidence appear in `capability_list`. Disabled rows keep a
`refuse_reason` so agents can explain why a type is unavailable.

## §8 evidence notes (ship)

| OQ | v1 stance |
|----|-----------|
| 8.1 | Enabled set = curated matrix (`search_explain`, `catalogue_browse`, `skills_discover`, `gap_analysis`) |
| 8.2–8.5 | Assessment/RACI/action_plan remain **disabled** until criteria/evidence unlock; gap items require `framework_refs` |
| 8.6–8.7 | RACI refused — insufficient role evidence |
| 8.8–8.9 | All enabled caps available to all local users; no premium split in v1 |

## Enabled capabilities

| id | MCP surface | Deliverable types |
|----|-------------|-------------------|
| `search_explain` | `search_framework` / `explain_topic` | — |
| `catalogue_browse` | `catalogue_browse` / `catalogue_get_related` | — |
| `skills_discover` | `skills_discover` | — |
| `gap_analysis` | `generate_deliverable` (`type=gap_analysis`) | `gap_analysis` |

## Disabled (refuse)

| id | Reason (matrix) |
|----|-----------------|
| `maturity_assessment` | no assessment criteria for X — not enabled |
| `raci` | insufficient role evidence |
| `action_plan` | ActionPlan E2E deferred |

## Deliverables & exports

- **E2E type (clarify):** `gap_analysis` only — generate → schema validate → MD/Mermaid render.
- **Exports:** `assistant/outputs/{type}/{id}.json` + `.md`; append-only `assistant/outputs/INDEX.json`.
- **MCP discovery:** resource `lemo://outputs/index` mirrors INDEX (no auto-prune).
- **Boundary (9.12):** generation + local export only — never write external PM/backlog systems; never write `framework/` or `presentation/`.

## Agent usage

1. Call `capability_list` — honour `enabled` / refuse messages.
2. Call `generate_deliverable(type="gap_analysis", situation=…)` for GapAnalysis.
3. Call `validate_deliverable` for structural checks; treat grounding notes separately.
4. Read `lemo://outputs/index` (or INDEX.json) for durable artifacts.

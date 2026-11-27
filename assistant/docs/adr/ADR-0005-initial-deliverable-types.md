# ADR-0005: Initial deliverable types and exports

**Status:** Accepted  
**Date:** 2026-11-27  
**Speckit:** `006-capabilities-deliverables` · AWP **6.1–6.4**

## Context

Phase 5 needs evidence-gated application capabilities and durable exports
without inventing framework content or writing external PM systems.
Clarify (2026-11-27) locked GapAnalysis E2E only, curated `matrix.json`,
single MCP `generate_deliverable(type)`, sensitivity field, and append-only INDEX.

## Decision

| Concern | Choice |
|---------|--------|
| Capability SoT | Curated `assistant/data/capabilities/matrix.json` — never auto-enable |
| E2E deliverable (v1) | **GapAnalysis only** (`type=gap_analysis`) |
| Deferred types | Assessment / ActionPlan / RACI remain disabled with refuse reasons |
| Shared fields | id, type, title, created_at, framework_version, sensitivity, generator_version, sources, body |
| Schemas | Per-type JSON Schema under `assistant/schemas/deliverables/` |
| Human formats | Markdown + Mermaid diagram block on GapAnalysis render |
| Exports | `assistant/outputs/{type}/{id}.{json,md}`; append-only `INDEX.json` |
| MCP | `capability_list`, `generate_deliverable`, `validate_deliverable`, resource `lemo://outputs/index` |
| Boundary | No external backlog/PM write-back (9.12); no writes under `framework/` / `presentation/` |

## Consequences

- SC-001–SC-005 enforceable via generate/validate/render + INDEX/resource + matrix docs.
- Agents must call `capability_list` before inventing types; unsupported → structured refuse.
- OQ 8.x / 9.x advanced to provisional with ship evidence; ActionPlan/Assessment unlock needs later matrix evidence + schemas.

## Alternatives considered

- Multiple E2E types in v1 — rejected (clarify: GapAnalysis only).
- Separate MCP tools per deliverable type — rejected (single `generate_deliverable(type)`).
- Auto-prune INDEX — rejected (append-only).
- External PM sync — rejected (§19 / 9.12).

# Contract: Deliverables & capabilities (006)

**Post-clarify 2026-11-27** · Live registry must list only implemented tools (CI + health `catalogue_match`).

## MCP tools

| Tool | Input | Output |
|------|-------|--------|
| `capability_list` | `{}` | enabled CapabilityDescriptors (from curated matrix) |
| `generate_deliverable` | `{type, situation, options?}` | `{deliverable, paths, grounding?}` or refuse |
| `validate_deliverable` | `{path}` or `{json}` | ValidationResult (structural ± grounding) |

v1: `type` must be `gap_analysis` for successful generate; other types → `unsupported_type` / refuse-until-evidence.

## Resources

- `lemo://outputs/index` → INDEX.json contents (append-only mirror)
- Optional `lemo://schemas/deliverables/{type}`

## Schemas

Publish under `assistant/schemas/deliverables/{type}.schema.json` with:

- `$id` relative to repo
- required shared fields from data-model (incl. `sensitivity`)
- `additionalProperties` controlled per type

## Normative rules

1. Structural validity ≠ grounding quality — both checked; report separately.
2. Unsupported type/capability → structured refuse (`unsupported_capability` / `unsupported_type`).
3. Exports ONLY under `assistant/outputs/` or configured non-framework/non-presentation dir.
4. Update `INDEX.json` atomically after successful export (**append-only** in v1; no auto-prune).
5. Never write external Jira/Linear/etc. backlogs.
6. Curated matrix SoT: `assistant/data/capabilities/matrix.json` — never auto-enable from retrieval alone.
7. `sensitivity` required on deliverables; no separate confidential tree in 006.

## Docs / ADR

- Capability matrix: curated JSON + `assistant/docs/capability-matrix.md`
- ADR-0005 initial deliverable types (GapAnalysisReport E2E)
- OPEN-QUESTIONS 8.x/9.x; extend `mcp-capability-catalogue.md`

## Error codes (structured)

| code | When |
|------|------|
| `unsupported_capability` | Not enabled in matrix |
| `unsupported_type` | Deliverable type not enabled / not E2E in v1 |
| `schema_invalid` | JSON fails schema |
| `ungrounded` | Structural OK but grounding check fails |
| `export_path_forbidden` | Attempt to write under framework/presentation |

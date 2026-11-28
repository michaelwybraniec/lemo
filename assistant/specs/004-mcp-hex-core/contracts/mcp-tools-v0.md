# Contract: MCP tools v0 (004) — excellent

## Transport

stdio MCP server process; config: framework root (RO allowlist), data dirs under `assistant/data/`.

## Tools (normative)

### `health`
- Always callable.
- Returns HealthReport; may be `degraded` if index empty but process up.

### `search_framework`
- Delegates to `RetrievalPort.search`.
- MUST NOT access SQLite/Chroma except via ports/adapters from use case.
- Empty index → `{ "hits": [], "degraded": true, "message": "…" }` or equivalent structured form.

### `explain_topic`
- Delegates to search (if needed) + `GroundingPort.ground`.
- MUST honour abstain/partial/covered from `003` contract.

## Resources

- `lemo://health`
- `lemo://docs/capability-catalogue` — **implemented only**; generated or CI-validated from live tool registry (mismatch = fail; clarify 2026-11-27)

## Prompts

- `situation_to_scope` — must not instruct model to invent framework content.

## Compatibility gate

Document smoke in `assistant/docs/mcp-capability-catalogue.md` after **MCP Inspector** stdio test (required for SC-001). Claude Desktop optional — record client + version if tested.

## Forbidden

- Domain importing MCP SDK types
- Aspirational tools in catalogue
- Catalogue/registry drift without failing CI **and** health `catalogue_match` check
- Writes to `framework/` / `presentation/`
- Logging secrets


## Error codes (structured)

| code | When |
|------|------|
| `index_empty` | Search/explain with no chunks |
| `framework_unreachable` | Allowlisted path missing |
| `degraded` | Partial subsystem failure (chroma/sqlite) |
| `abstain` | Grounding outside coverage (also status field) |

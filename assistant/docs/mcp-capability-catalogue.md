# MCP capability catalogue (v0)

**Live source of truth**: `lemo.adapters.mcp_stdio.catalogue.TOOL_REGISTRY`  
(must equal `IMPLEMENTED_TOOLS` in `lemo.application.health`).  
Resource URI: `lemo://docs/capability-catalogue` (markdown from `catalogue_markdown()`).

Drift between catalogue/docs and the live registry **fails CI**
(`tests/mcp/test_catalogue_match.py`) and health check `catalogue_match`.

## Cloud disclosure

Claude's model runs in Anthropic's cloud; prompts and retrieved passages may
be sent to Anthropic even when the MCP server, framework files, databases, and
generated outputs remain local. Local MCP does **not** imply fully local
inference. Local LLM is not required for v1 (OQ 15.6).

## Implemented tools

| Tool | Purpose |
|------|---------|
| `health` | HealthReport: status, stores, `catalogue_ok`, cloud disclosure |
| `search_framework` | Hybrid RRF search; empty index → degraded / `index_empty` |
| `explain_topic` | Grounded explain; `covered` / `partial` / `abstain` |
| `catalogue_browse` | Browse rebuilt CatalogueConcept entries |
| `catalogue_get_related` | Related concepts with provenance labelling |
| `skills_discover` | Rank curated skills for a situation (never fabricates) |
| `capability_list` | Enabled capabilities from curated matrix |
| `generate_deliverable` | Generate by type (v1: `gap_analysis` only) |
| `validate_deliverable` | Schema validate (+ grounding notes) |
| `diagnostics` | DiagnosticReport (health + pinned tag + content-hash local mods; scrubbed) |

## Resources

| URI | Status |
|-----|--------|
| `lemo://health` | HealthReport JSON |
| `lemo://docs/capability-catalogue` | Markdown from live registry |
| `lemo://catalogue/{concept_id}` | CatalogueConcept JSON (or not_found) |
| `lemo://outputs/index` | Append-only exports INDEX |

## Prompts

| Name | Status |
|------|--------|
| `situation_to_scope` | Implemented — must not invent framework content |
| `discover_skills_for_situation` | Implemented — call `skills_discover`; follow skill steps; optional listed tools only when available; never invent skills |

Human skills index: [`skills-catalogue.md`](./skills-catalogue.md) — Spec→Skill→Tools; three modes (MCP / no-tools / symbiosis); **no** `run_skill` / `invoke_skill` (ADR-0008).

## Error codes (contract)

| code | When |
|------|------|
| `index_empty` | Search/explain with no chunks / no hits |
| `framework_unreachable` | Allowlisted framework path missing |
| `degraded` | Partial subsystem failure (e.g. empty index on health) |
| `abstain` | Grounding outside coverage |
| `catalogue_mismatch` | Live registry ≠ catalogue names |
| `remote_repo_url_without_path` | Gap analysis: remote GitHub/GitLab URL without usable `options.repo_path` (008) |
| `repo_path_missing` | `options.repo_path` set but missing / not a directory (008) |
| `repo_path_forbidden` | Symlink escape / path safety refuse (008) |
| *(009 fidelity)* | Gap export: `covered` = repo-backed; `framework_context` = retrieval orientation; missing Dockerfile/compose ≠ Dimension 12; `applicability` for local-only N/A; allowlist depth ≤ 2; `framework_version` from MANIFEST |

## MCP Inspector / stdio smoke (SC-001)

**Required** for Speckit SC-001. Claude Desktop optional.

### Procedure

```bash
cd assistant
# GUI
npx @modelcontextprotocol/inspector \
  -e PYTHONPATH=src \
  .venv/bin/python -m lemo.adapters.mcp_stdio.server

# CLI (non-interactive)
npx @modelcontextprotocol/inspector --cli \
  -e PYTHONPATH=src \
  .venv/bin/python -m lemo.adapters.mcp_stdio.server \
  --method tools/list
```

Automated CI smoke: `tests/mcp/test_stdio_smoke.py` (MCP Python SDK `ClientSession`).

### Results (2026-11-27)

| Field | Value |
|-------|-------|
| Client | **MCP Inspector CLI** + MCP Python SDK `ClientSession` |
| Inspector version | `@modelcontextprotocol/inspector` **2.17.0** |
| SDK version | mcp **2.3.0** |
| Protocol | `2025-11-25` |
| Server | `lemo` `0.3.0` |
| Date | 2026-11-27 |
| `tools/list` (SDK smoke) | `health`, `search_framework`, `explain_topic`, `catalogue_browse`, `catalogue_get_related`, `skills_discover`, `capability_list`, `generate_deliverable`, `validate_deliverable`, `diagnostics` |
| `tools/list` (Inspector CLI, earlier) | `health`, `search_framework`, `explain_topic` (pre-005; re-run for full list) |
| `health` (Inspector CLI) | `status=degraded` (empty default index); `cloud_disclosure` present; `catalogue_ok=true`; `code=degraded` |
| `explain_topic` abstain (Inspector CLI) | `status=abstain`, `code=abstain` |
| SDK stdio smoke | `tests/mcp/test_stdio_smoke.py` (CI) |
| Claude Desktop (optional) | _not tested_ |

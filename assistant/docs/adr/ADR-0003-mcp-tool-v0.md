# ADR-0003: MCP tool surface v0

**Status:** Accepted  
**Date:** 2026-11-27  
**Speckit:** `004-mcp-hex-core` · AWP **4.2–4.4**

## Context

Lemo exposes a local stdio MCP server for Claude Desktop / Inspector. Catalogue must list only implemented tools; drift fails CI and health. Domain must not import MCP SDK types.

## Decision

| Concern | Choice |
|---------|--------|
| Transport | stdio (`lemo-mcp` / `python -m lemo.adapters.mcp_stdio.server`) |
| Tools v0 | `health`, `search_framework`, `explain_topic` |
| Resources | `lemo://health`, `lemo://docs/capability-catalogue` |
| Prompt | `situation_to_scope` (no invent-framework instructions) |
| Registry | `TOOL_REGISTRY` in `adapters/mcp_stdio/catalogue.py` ≡ `IMPLEMENTED_TOOLS` |
| Catalogue policy | Generated from live registry; aspirational tools forbidden |
| Cloud | `cloud_disclosure` on HealthReport + docs (Anthropic cloud) |
| Threading | SQLite connections use `check_same_thread=False` for MCP worker threads |

## Consequences

- SC-001: stdio protocol smoke recorded (MCP Python SDK ClientSession; Inspector GUI optional follow-up).
- SC-003/SC-004 enforced by unit tests + health `catalogue_match`.
- OQ 10.1–10.6 provisionally confirmed; Desktop matrix remains for `007` / optional Desktop test.

## Alternatives considered

- HTTP/SSE-only server — deferred; stdio primary for Claude Desktop.
- Larger tool surface in v0 — rejected (catalogue reality rule).

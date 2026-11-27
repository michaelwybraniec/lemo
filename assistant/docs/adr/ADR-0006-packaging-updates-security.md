# ADR-0006: Packaging updates, local-mod, and MCP security

**Status:** Accepted  
**Date:** 2026-11-27  
**Speckit:** `007-packaging-ops-qa` · AWP **7.1–7.5**

## Context

Phase 6 productises install, diagnostics, updates, and QA. Clarify locked
tags-only updates, content-hash local-mod detection, document-only Desktop
MCP config, confidential MCP redaction, and pytest as the eval ship gate.

## Decision

| Concern | Choice |
|---------|--------|
| Update channel | GitHub **release tags only** |
| Local-mod detection | **Content-hash inventory** vs pinned release manifest (no git required) |
| Desktop MCP | **Document-only** snippet in `docs/install.md` |
| Confidential on MCP | **Redact** to id/type/sensitivity |
| Eval ship gate | **Pytest seeded suite** (no mandatory human inferred-edge review) |
| Runtimes | Docker preferred + first-class native scripts |

## Consequences

- SC-001–SC-005 enforceable via compose config, diagnostics, security tests, eval ship-gate.
- OQ 13–18 advanced with ship evidence; Desktop full smoke matrix may still deepen later.

## Alternatives considered

- Branch-tip consumer updates — rejected (clarify).
- Git-only local-mod — rejected (archive installs).
- Auto Desktop config write — rejected (clarify).

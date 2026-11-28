# Quickstart: Packaging / Ops / QA (007)

**Post-clarify 2026-11-27** · Validation guide (not implementation).

## Goal

Prove Docker + native install, diagnostics/local-mod, secure defaults, eval ship gate, and docs.

## Execute

AWP **`7.1` → `7.5`** (parent **`7.0`**). Speckit defines; no `/speckit-implement`.

## Prerequisites

- `006` shipped (GapAnalysis + MCP deliverable tools)
- Docker available **or** native Python 3.11+ path
- Framework path readable (RO)

## Critical docs

- `docs/install.md` — Docker + native; OS matrix; **paste-ready Claude Desktop MCP snippet**; **15.6**; cloud disclosure
- `docs/mcp-capability-catalogue.md` — live tools only
- Security notes — allowlist + confidential MCP redaction

## Verify (map → SC)

| Check | Expect |
|-------|--------|
| `docker compose config` (or equiv.) | Valid; framework mount RO |
| Native path from install.md | MCP/`lemo` starts without Docker |
| Desktop config | Documented snippet only — no installer write |
| `diagnostics` / extended health | versions + **pinned tag** + **content-hash** local mods |
| Update preview | Diffs vs **release tag** manifest; confirm before overwrite |
| Pytest evaluation | retrieval, grounding, abstain, deliverable, security green |
| MCP INDEX / outputs | Confidential entries redacted (no paths/content) |
| `git status -- framework presentation` | No Lemo writes |
| OPEN-QUESTIONS 13–18 + §20 | Updated only with evidence |

## References

[contracts/install-and-security.md](./contracts/install-and-security.md) · [data-model.md](./data-model.md) · [plan.md](./plan.md) · AWP `7.1`–`7.5`

# ADR-0008: Skills portable contract (Spec → Skill → Tools)

**Status:** Proposed  
**Date:** 2026-11-28  
**Speckit:** `012-skills-portable-contract` · AWP **12.0** (foundation) → **12.1+** (Accepted decisions)

## Context

Lemo ships curated skills (`005`) discoverable via MCP, but skills must remain
**non-MCP primitives** that also run offline (checklist + framework citations) and
in symbiosis (skill owns procedure/eval; MCP owns grounded retrieval + validated
outputs). Anthropic Agent Skills / MCP Builder packaging informs dual export
(`SKILL.md` + `reference/`). Constitution: all artifacts under `assistant/`; no
writes to `framework/` or `presentation/`.

## Decision (foundation — 12.0)

| Concern | Choice |
|---------|--------|
| Tool names on skills | Allowlist = `IMPLEMENTED_TOOLS` via `application/skills/tool_allowlist.py` |
| Skill runners as MCP tools | **Forbidden** — no `run_skill` / `invoke_skill` in registry |
| Skills SoT | Curated `assistant/data/catalogue/skills.json` + `SkillsService` |
| Paths | Assistant-scoped only; cite framework Markdown read-only |

Full Accepted decisions (three modes, dual packaging, MCP Builder Domain skill,
eval shape, Client handoff) land in **AWP 12.1** / US1 docs from `specs/012/research.md` D1–D8.

## Related

- Speckit: `assistant/specs/012-skills-portable-contract/`
- Contract: `contracts/skills-portable-contract.md`
- SoT: `SkillsService` · `assistant/data/catalogue/skills.json`
- Prior: ADR-0004 (catalogue/skills), ADR-0003 (MCP tools)

## Alternatives considered (stub)

- One MCP tool per skill — rejected (surface explosion; breaks offline path).
- Free-text tool strings — rejected (unverifiable; FR-013).

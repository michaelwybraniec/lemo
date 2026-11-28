# ADR-0008: Skills portable contract (Spec → Skill → Tools)

**Status:** Accepted  
**Date:** 2026-11-28  
**Speckit:** `012-skills-portable-contract` · AWP **12.0**–**12.7**

## Context

Lemo ships curated skills (`005`) discoverable via MCP, but skills must remain
**non-MCP primitives** that also run offline (checklist + framework citations) and
in symbiosis (skill owns procedure/eval; MCP owns grounded retrieval + validated
outputs). Anthropic Agent Skills / MCP Builder packaging informs dual export
(`SKILL.md` + `reference/`). Constitution: all artifacts under `assistant/`; no
writes to `framework/` or `presentation/`.

## Decision

| # | Concern | Choice |
|---|---------|--------|
| D1 | Skills vs MCP | Skills are playbooks; **no** `run_skill` / `invoke_skill` MCP tools |
| D2 | Run modes | Same skill: **MCP** / **no-tools** / **symbiosis** (all first-class) |
| D3 | Export layout | Anthropic-shaped folders under `assistant/data/catalogue/skills/<id>/` |
| D4 | SoT | Curated `skills.json`; `SKILL.md` is **compiled** (drift-checked) |
| D5 | Tool names | Allowlist = `IMPLEMENTED_TOOLS` via `tool_allowlist.py` |
| D6 | MCP Builder | Process for evolving Lemo MCP + Domain skill `skill-mcp-builder-lemo` (no vendoring into `framework/`) |
| D7 | vs Client `011` | 012 = contract/data/export/eval/handoff; 011 US3 = Client invoke UX |
| D8 | Eval | Trajectory fixtures + read-only MCP verifiable Qs; no `framework/` mutation |
| — | Paths | Assistant-scoped only; cite framework Part III §7 / Part IV §9.3a read-only |

Empty `required_tools` ⇒ offline-valid. Discover never invents skill ids.

**Export regenerate policy:** commit compiled folders under
`assistant/data/catalogue/skills/<id>/`. After editing `skills.json`, run
`python -m lemo.application.skills.export` and commit the diff (or fail CI on
`python -m lemo.application.skills.export --check`).

## Consequences

- SC-001…SC-008 enforceable via docs, validate/ship-set, export drift, trajectory, MCP evals.
- Client `011` US3 consumes handoff fields without parallel skill semantics.
- Harness churn (Cursor/Claude/Codex) does not rewrite skill intent if SoT stays JSON.

## Alternatives considered

- One MCP tool per skill — rejected (surface explosion; breaks offline path).
- Free-text tool strings — rejected (unverifiable; FR-013).
- SKILL.md as SoT — rejected (discover/validate already JSON-native).
- Fold 012 into 011 US3 — rejected (mixes SPA with catalogue SoT).

## Related

- Speckit: `assistant/specs/012-skills-portable-contract/`
- Docs: `docs/skills-catalogue.md`
- SoT: `SkillsService` · `assistant/data/catalogue/skills.json`
- Prior: ADR-0004 (catalogue/skills), ADR-0003 (MCP tools)

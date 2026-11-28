# Implementation Plan: Skills portable contract

**Branch**: `012-skills-portable-contract` | **Date**: 2026-11-28 | **Spec**: [spec.md](./spec.md)

**Canonical design:** [`../../../base.md`](../../../base.md) (`assistant/base.md` §7 / §10)  
**Program:** [`../001-lemo-full-product/`](../001-lemo-full-product/) · **OQ:** [`../OPEN-QUESTIONS.md`](../OPEN-QUESTIONS.md) · **Chronology:** [`../SPECS.md`](../SPECS.md)  
**Execution:** Speckit defines; AWP ships (`12.0`–`12.6`) — **one user story at a time** (US1 → US6).  
**Depends on:** `005-catalogue-skills` + `006-capabilities-deliverables` (**shipped**)  
**Feeds:** `011-client-workspace-depth` US3 (Client invoke consumes contract fields)  
**Design sections:** base §7 skills, §10 MCP; framework Part III §7 / Part IV §9.3a (**read-only cite**)  
**External pattern:** [MCP Builder / Anthropic Agent Skills](https://www.claudeskills.org/docs/skills-cases/mcp-builder)

## Summary

Make **Spec → Skill → Tools** explicit so the same curated skill runs in three modes (MCP / no-tools / symbiosis). Extend `SkillEntry` with User Spec slice, tool policy, success (outcome + trajectory), and recovery; upgrade Domain ship set; dual-package as Anthropic-shaped folders compiled from `skills.json`; add trajectory + MCP Builder–style read-only evals. **No** `run_skill` MCP tool. Doctrine lives in assistant docs/ADR only (constitution: no `framework/` writes).

## Technical Context

**Language/Version**: Python 3.11+ (`lemo` package)  
**Primary Dependencies**: Existing `lemo` hex + MCP stdio (`005`/`006`); curated `skills.json`; capability matrix for tool-name allowlist; pytest  
**Storage**:  
- SoT curated: `assistant/data/catalogue/skills.json`  
- Exports: `assistant/data/catalogue/skills/<id>/{SKILL.md,reference/,…}` (compiled)  
- Docs/ADR under `assistant/docs/`  
- Framework Markdown remains RO SoT for doctrine cites  
**Testing**: pytest skills validate/discover; export drift; trajectory fixtures; MCP read-only eval fixtures in ship gate  
**Target Platform**: Local MCP stdio + exported skill folders for Cursor/Claude/Codex; Client consume via `011`  
**Project Type**: Hexagonal modular monolith under `assistant/src/lemo/`  
**Performance Goals**: Discover unchanged order; export compile cheap (Domain set ≤10 skills)  
**Constraints**: assistant-only writes; framework RO; presentation untouched; skills ≠ MCP tools; tools → use cases; evidence-only skills; empty `required_tools` ⇒ offline-valid  
**Scale/Scope**: Six user stories; ~6–7 Domain skills; no Workflow entity; no skill marketplace  

## Constitution Check

| Gate | Pre-design | Post-design |
|------|------------|-------------|
| Assistant-scoped paths | PASS | PASS — `data/catalogue/`, `lemo/`, docs, specs, tests only |
| Framework/presentation isolation | PASS | PASS — cite §7/§9.3a; no Speckit/export SoT into `framework/` |
| Framework authority / abstain | PASS | PASS — `framework_refs` + evidence_only; no invent skills/doctrine |
| Hexagonal modular monolith | PASS | PASS — extend SkillsService/domain; MCP adapter pass-through only |
| Speckit define / AWP ship | PASS | PASS — plan/tasks define; AWP `12.x` ships US-by-US |
| Production quality | PASS | PASS — validate + export drift + eval ship gate |

## Project Structure

### Documentation (this feature)

```text
specs/012-skills-portable-contract/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/skills-portable-contract.md
├── checklists/requirements.md
├── spec.md
└── tasks.md                 # /speckit-tasks — not this command
```

### Source / deliverables (at ship)

```text
assistant/src/lemo/
  domain/catalogue/models.py          # SkillEntry + contract fields
  application/skills/service.py       # validate ship-set / tool allowlist
  application/skills/export.py        # compile skills.json → SKILL folders (new)
  adapters/mcp_stdio/                 # skills_discover payload includes new fields
assistant/data/catalogue/
  skills.json                         # curated SoT (extended)
  skills/<id>/SKILL.md                # compiled Anthropic-shaped export
  skills/<id>/reference/              # tool policy + symbiosis notes
  skills/<id>/evaluations/            # optional per-skill fixtures
assistant/docs/
  skills-catalogue.md                 # three modes + contract
  adr/ADR-0008-skills-portable-contract.md
  evaluation/                         # trajectory + MCP read-only suite notes
  handoff-011-skill-invoke.md         # Client US3 consume fields
assistant/tests/skills/               # validate, discover, export drift
assistant/tests/evaluation/           # trajectory + mcp read-only fixtures
```

**Structure Decision**: Extend existing catalogue/skills hex packages; add export application module; keep MCP as thin inbound adapter. No Client UI in this feature.

## Complexity Tracking

None unjustified. Dual packaging (JSON SoT + compiled SKILL folders) matches Anthropic Agent Skills + Lemo catalogue; simpler “JSON only” rejected because offline/Cursor portability is an explicit goal.

## Approach (post-clarify)

1. **US1** — ADR + update `skills-catalogue.md` (and MCP catalogue cross-link): Spec→Skill→Tools; three modes; no `run_skill`.
2. **US2** — Extend `SkillEntry` + validate (tool names ⊆ live capability/MCP tool ids; empty required OK; ship-set requires steps + success/recovery).
3. **US3** — Upgrade four existing skills; add `skill-user-spec-write`, `skill-gap-analysis-compose`, `skill-mcp-builder-lemo` (MCP Builder four phases adapted to Lemo).
4. **US4** — Compiler: `skills.json` → Anthropic folders; CI drift check (regenerate or fail).
5. **US5** — Trajectory fixtures + ≥5 read-only MCP verifiable Qs; wire ship gate.
6. **US6** — Handoff doc for `011` US3 (fields → allow/refuse); SPECS cross-link.

## Speckit ↔ AWP map (provisional until tasks.md)

| Story | AWP (provisional) |
|-------|-------------------|
| Foundation / parent | **12.0** |
| US1 docs + ADR | **12.1** |
| US2 schema + validate | **12.2** |
| US3 Domain ship set | **12.3** |
| US4 export compile | **12.4** |
| US5 evals | **12.5** |
| US6 Client handoff | **12.6** |

Exact Speckit T-ids land in `/speckit-tasks`.

## Ship gates

- Skills validate + discover tests green; no fabricated skill ids  
- Export drift check green for ship set  
- Trajectory + MCP read-only eval fixtures in ship gate  
- MCP smoke / grounding abstain regressions green  
- No `run_skill` (or equivalent) in MCP registry  
- Handoff doc linked from SPECS / `011`  

## Deferred

- Workflow entity; Domain→Core→Always-on automation  
- Vendoring upstream Anthropic MCP Builder skill files into the repo  
- Client invoke UI (`011` US3)  
- Writing doctrine into `framework/` Markdown  
- New deliverable types beyond GapAnalysis compose of existing generate/validate  

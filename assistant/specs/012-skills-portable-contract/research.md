# Research: Skills portable contract (012)

**Date**: 2026-11-28  
**Spec**: [spec.md](./spec.md) · **Plan**: [plan.md](./plan.md)

## Decisions

### D1 — Skills remain non-MCP primitives

- **Decision**: Do not add `run_skill` / `invoke_skill` MCP tools. MCP stays discover + knowledge + deliverable tools; skills are curated playbooks.
- **Rationale**: Matches `assistant/base.md` §7/§10, shipped `005`, and Anthropic Agent Skills (procedure packages, not protocol primitives). Prevents harness lock-in.
- **Alternatives considered**: One MCP tool per skill (rejected — explodes surface, duplicates steps); generic run_skill (rejected — buries trajectory and offline path).

### D2 — Three run modes as product contract

- **Decision**: Document and test **MCP**, **no-tools**, and **symbiosis** as first-class modes of the *same* skill.
- **Rationale**: Specs > agents; empty `required_tools` ⇒ offline-valid; MCP accelerates grounding/validation only.
- **Alternatives considered**: MCP-required skills only (rejected — breaks Cursor/no-server use); separate “lite” skills (rejected — dual maintenance).

### D3 — Anthropic Agent Skills folder layout for export

- **Decision**: Compile each Domain skill to `assistant/data/catalogue/skills/<id>/` with thin `SKILL.md` + `reference/` (+ optional `scripts/`, `evaluations/`), following MCP Builder packaging ideas.
- **Rationale**: Portable to Claude/Cursor/Codex; progressive loading; aligns with framework §9.3a “stable spec → recompile instructions.”
- **Alternatives considered**: Export only a single markdown dump (weaker progressive load); put exports under `framework/skills/` (constitution forbids Speckit/export SoT in `framework/`).

### D4 — Curated JSON remains SoT; SKILL.md is compiled

- **Decision**: `skills.json` is the editable source of truth; Agent Skills folders are generated (CI drift fail or regenerate-on-ship).
- **Rationale**: Avoids ad-hoc chat rewrites and divergent copies; same as MCP Builder “skill folder” with a Lemo catalogue spine.
- **Alternatives considered**: SKILL.md as SoT (rejected — discover/validate already JSON-native); hand-maintain both (rejected — drift).

### D5 — Tool policy allowlist against live capabilities

- **Decision**: `required_tools` / `optional_tools` / `forbidden_tools` values MUST be names from the existing MCP/capability surface (e.g. `search_framework`, `explain_topic`, `skills_discover`, `generate_deliverable`, `validate_deliverable`, `catalogue_browse`, …). Unknown names fail validation.
- **Rationale**: FR-013; prevents inventing tools; keeps symbiosis honest.
- **Alternatives considered**: Free-text tool strings (rejected — unverifiable); bind to Python callables (rejected — couples domain to adapters).

### D6 — MCP Builder as process + one Domain skill

- **Decision**: Use MCP Builder’s four phases (research → implement → review → eval) as the process for evolving Lemo MCP; ship `skill-mcp-builder-lemo` as a Domain playbook citing Lemo hex/MCP docs — do not vendor upstream skill binary/content into `framework/`.
- **Rationale**: User intent to use Anthropic MCP Builder pattern; constitution + grounding forbid inventing framework doctrine from external blogs.
- **Alternatives considered**: Copy entire upstream skill tree into repo (rejected — licensing/drift/authority); ignore MCP Builder (rejected — user asked to include).

### D7 — Split with 011

- **Decision**: 012 owns contract/schema/export/eval/handoff; 011 US3 owns Client micro-flow UX consuming those fields.
- **Rationale**: Keeps Client depth shippable without blocking portable packaging; avoids two sources of skill semantics.
- **Alternatives considered**: Fold all of 012 into 011 US3 (rejected — mixes SPA work with catalogue SoT).

### D8 — Eval shape

- **Decision**: (1) Trajectory fixtures: situation → expected skill id(s) + tool policy; fabricate-id negatives. (2) MCP Builder–style read-only verifiable Qs (≥5) for Lemo tools — stable answers, no `framework/` mutation.
- **Rationale**: Spec SC-005/SC-006; MCP Builder Phase 4; framework §9.3a ~80% trajectory guidance adapted to small local suite.
- **Alternatives considered**: LLM-as-judge only (rejected — flaky for ship gate); outcome-only evals (rejected — misses tool policy).

## Resolved clarifications

All spec Clarifications session 2026-11-28 defaults retained. No remaining NEEDS CLARIFICATION in Technical Context.

## References

- Spec `012` Clarifications + FR/SC  
- `005` skills catalogue + contracts  
- `assistant/docs/skills-catalogue.md` (to extend)  
- framework Part III §7 / Part IV §9.3a (read-only)  
- https://www.claudeskills.org/docs/skills-cases/mcp-builder  

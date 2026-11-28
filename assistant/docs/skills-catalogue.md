# Skills catalogue (v1 + portable contract)

**Source of truth (curated):** `assistant/data/catalogue/skills.json`  
**Runtime:** `lemo.application.skills.SkillsService` · MCP tool `skills_discover`  
**Design:** `assistant/base.md` §7 · Speckit `005-catalogue-skills` · Speckit `012-skills-portable-contract`  
**ADR:** [`adr/ADR-0008-skills-portable-contract.md`](./adr/ADR-0008-skills-portable-contract.md)

Skills are **not** MCP primitives. Each entry is a human-authored playbook that
must cite framework evidence via `framework_refs`. Discover ranks **only** those
curated entries — it never fabricates new skill ids from retrieval hits.
There is **no** MCP `run_skill` / `invoke_skill` tool.

## Spec → Skill → Tools

| Layer | Job |
|-------|-----|
| **User Spec** | Done bar, non-goals, clock, eval (framework Part III §7 — cite only) |
| **Skill** | Portable playbook that slices that contract (steps, refs, trajectory) |
| **Tools / MCP** | Optional adapters for retrieval and validated outputs |
| **Agent / harness** | Replaceable runner that follows the skill |

Framework Part IV §9.3a (skill packaging) is cited read-only; doctrine for Lemo
lives in this doc and ADR-0008 under `assistant/`.

## Three run modes (first-class)

The **same** curated skill must support:

1. **With MCP** — `skills_discover` → follow steps → call listed tools when available (`search_framework`, `generate_deliverable`, …).
2. **No-tools (offline)** — numbered steps + `framework_refs` as a human/agent checklist; **no Lemo server required** for understanding. Empty `required_tools` means offline-valid.
3. **Symbiosis** — skill owns procedure + outcome/trajectory eval; MCP owns grounded retrieval and schema-validated outputs.

### SC-001 reviewer checklist

Confirm published docs state all five:

- [ ] Three run modes named (MCP / no-tools / symbiosis)
- [ ] Spec → Skill → Tools layering
- [ ] Offline / no-tools path is first-class (not a footnote)
- [ ] Skills ≠ MCP tools (no `run_skill`)
- [ ] Symbiosis: skill = procedure/eval; MCP = grounding/validation

## §4.4 v1 policy (inferred relationships)

Applies to catalogue **relationships** (and how skills may cite them):

| Rule | v1 behaviour |
|------|----------------|
| Inferred edges | Allowed when evidenced in MANIFEST / inspection inventory |
| Labelling | Every inferred edge has `provenance=inferred` and a `label_for_ui` containing “inferred” |
| Maintainer gate | **Not required for v1** — optional human review workflow deferred to later docs / `007` |
| Explicit edges | `provenance=explicit` when taken from MANIFEST parent or framework-map relations |

This closes the v1 product stance for OQ **4.4**. Labelling remains mandatory (SC-002).

## SkillEntry shape (summary)

| Field | Required | Notes |
|-------|----------|-------|
| `id` | yes | Stable curated id (`skill-…`) |
| `title` / `purpose` | yes | Human-readable |
| `situations` | yes | NL phrases used for discover ranking |
| `framework_refs` | yes | Each ref needs `path` and/or `manifest_id` |
| `evidence_only` | yes | Must be `true` in v1 |
| `steps` | ship-set: yes | Numbered guidance — **no** Workflow entity |
| `implements_user_spec_slice` | ship-set: yes | PRIMARY slice this skill implements |
| `template_ref` | no | Optional template path (cite only) |
| `required_tools` | yes (may be **empty**) | Empty ⇒ offline-valid; names ⊆ allowlist |
| `optional_tools` / `forbidden_tools` | yes (may be empty) | Names ⊆ allowlist |
| `success_outcome` / `success_trajectory` | ship-set: yes | Done bar + expected path |
| `recovery` | ship-set: yes | Failure → fix |
| `inputs` / `outputs` / `prerequisites` | no | Documentary |
| `export_path` | no | Relative Anthropic export folder when compiled |

Invalid skills (missing `framework_refs`, bad refs, `evidence_only≠true`, unknown tools) are
rejected on load/validate. Ship-set gate is stricter (`validate_ship_set`).

Tool allowlist: `lemo.application.skills.tool_allowlist` (= `IMPLEMENTED_TOOLS`).

## Curated skills (ship set)

| id | Title | Situations (abbrev.) |
|----|-------|----------------------|
| `skill-agentic-sdlc-adoption` | Agentic SDLC adoption scoping | adopting agentic SDLC; AI agents into delivery |
| `skill-twelve-dimensions-scan` | Twelve dimensions organisational scan | organisational readiness; dimension assessment |
| `skill-implementation-roadmap-phase` | Implementation roadmap phase selection | implementation roadmap; phased transformation |
| `skill-codebase-current-state` | Codebase / product current-state assessment | assess codebase; local repo readiness; market readiness with `repo_path` |
| `skill-user-spec-write` | Write or refine a User Spec | write a user spec; define done bar |
| `skill-gap-analysis-compose` | Compose a GapAnalysis deliverable | gap analysis; generate gap analysis |
| `skill-mcp-builder-lemo` | MCP Builder process for Lemo server | add MCP tool; harden Lemo MCP; write MCP evals |

Full refs and steps live in `skills.json`. Domain ids: `DOMAIN_SHIP_SET_IDS` in `application/skills/ship_set.py`. All ship-set skills have empty `required_tools` (offline-first). Adding a skill = PR to that file with evidence-backed `framework_refs` only.

## Discovery

```text
skills_discover(situation, top_k=5)
  → ranks curated skills by situation token overlap (+ optional retrieval path boost)
  → returns ⊆ curated set (never invents ids)
  → surfaces contract fields when present
```

Prompt: `discover_skills_for_situation` — call `skills_discover`; follow skill steps;
use listed optional tools only when available; empty required_tools ⇒ checklist OK offline;
never invent skills.

## Dual packaging (012)

Stable SoT: `skills.json`. Compiled Anthropic-shaped folders (AWP **12.4**):

`assistant/data/catalogue/skills/<id>/{SKILL.md,reference/…}`

## Client invoke

Field → allow/refuse mapping for Client / Speckit `011` US3:
[`handoff-011-skill-invoke.md`](./handoff-011-skill-invoke.md) (AWP **12.6**).

## Related docs

- MCP live registry: [`mcp-capability-catalogue.md`](./mcp-capability-catalogue.md)
- Catalogue rebuild / browse: `assistant/data/catalogue/concepts.json`, `relationships.json`
- ADR-0004: [`adr/ADR-0004-catalogue-persistence.md`](./adr/ADR-0004-catalogue-persistence.md)
- ADR-0008: [`adr/ADR-0008-skills-portable-contract.md`](./adr/ADR-0008-skills-portable-contract.md)

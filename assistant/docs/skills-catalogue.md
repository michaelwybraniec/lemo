# Skills catalogue (v1)

**Source of truth (curated):** `assistant/data/catalogue/skills.json`  
**Runtime:** `lemo.application.skills.SkillsService` · MCP tool `skills_discover`  
**Design:** `assistant/base.md` §7 · Speckit `005-catalogue-skills`

Skills are **not** MCP primitives. Each entry is a human-authored playbook that
must cite framework evidence via `framework_refs`. Discover ranks **only** those
curated entries — it never fabricates new skill ids from retrieval hits.

## §4.4 v1 policy (inferred relationships)

Applies to catalogue **relationships** (and how skills may cite them):

| Rule | v1 behaviour |
|------|----------------|
| Inferred edges | Allowed when evidenced in MANIFEST / inspection inventory |
| Labelling | Every inferred edge has `provenance=inferred` and a `label_for_ui` containing “inferred” |
| Maintainer gate | **Not required for v1** — optional human review workflow deferred to later docs / `007` |
| Explicit edges | `provenance=explicit` when taken from MANIFEST parent or framework-map relations |

This closes the v1 product stance for OQ **4.4** (provisional until packaging docs
confirm any optional review path). Labelling remains mandatory (SC-002).

## SkillEntry shape (summary)

| Field | Required | Notes |
|-------|----------|-------|
| `id` | yes | Stable curated id (`skill-…`) |
| `title` / `purpose` | yes | Human-readable |
| `situations` | yes | NL phrases used for discover ranking |
| `framework_refs` | yes | Each ref needs `path` and/or `manifest_id` |
| `evidence_only` | yes | Must be `true` in v1 |
| `steps` | optional | Ordered guidance only — **no** Workflow entity |
| `inputs` / `outputs` / `prerequisites` | optional | Documentary |

Invalid skills (missing `framework_refs`, bad refs, `evidence_only≠true`) are
rejected on load/validate (`tests/skills/test_validate.py`).

## Curated skills (ship set)

| id | Title | Situations (abbrev.) |
|----|-------|----------------------|
| `skill-agentic-sdlc-adoption` | Agentic SDLC adoption scoping | adopting agentic SDLC; AI agents into delivery |
| `skill-twelve-dimensions-scan` | Twelve dimensions organisational scan | organisational readiness; dimension assessment |
| `skill-implementation-roadmap-phase` | Implementation roadmap phase selection | implementation roadmap; phased transformation |
| `skill-codebase-current-state` | Codebase / product current-state assessment | assess codebase; local repo readiness; market readiness with `repo_path` |

Full refs and steps live in `skills.json`. Adding a skill = PR to that file with
evidence-backed `framework_refs` only.

## Discovery

```text
skills_discover(situation, top_k=5)
  → ranks curated skills by situation token overlap (+ optional retrieval path boost)
  → returns ⊆ curated set (never invents ids)
```

Prompt: `discover_skills_for_situation` — instructs clients to call
`skills_discover` and not invent skills.

## Related docs

- MCP live registry: [`mcp-capability-catalogue.md`](./mcp-capability-catalogue.md)
- Catalogue rebuild / browse: `assistant/data/catalogue/concepts.json`, `relationships.json`
- ADR: [`adr/ADR-0004-catalogue-persistence.md`](./adr/ADR-0004-catalogue-persistence.md)

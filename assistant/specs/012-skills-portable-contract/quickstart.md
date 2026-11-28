# Quickstart validation: Skills portable contract (012)

Prove US1–US6 without inventing framework content. Prefer local pytest + doc checklist; MCP Inspector optional.

## Prerequisites

- `005`/`006` shipped skills + deliverables working  
- Framework path readable RO  
- Python env for `assistant/` pytest  
- Feature artifacts: [spec](./spec.md) · [plan](./plan.md) · [data-model](./data-model.md) · [contract](./contracts/skills-portable-contract.md)
- **012 foundation (AWP 12.0):** tool allowlist at `src/lemo/application/skills/tool_allowlist.py` (names ⊆ `IMPLEMENTED_TOOLS`); **no** MCP `run_skill` / `invoke_skill` (see `tests/mcp/test_no_run_skill.py`); ADR stub [`docs/adr/ADR-0008-skills-portable-contract.md`](../../docs/adr/ADR-0008-skills-portable-contract.md); skills SoT remains `data/catalogue/skills.json` + `SkillsService`

## US1 — Contract docs

1. Open `assistant/docs/skills-catalogue.md` + [`docs/adr/ADR-0008-skills-portable-contract.md`](../../docs/adr/ADR-0008-skills-portable-contract.md).  
2. SC-001 checklist (five bullets in skills-catalogue): three modes; Spec→Skill→Tools; offline first-class; skills ≠ MCP tools; symbiosis.  
3. Run: `pytest tests/docs/test_skills_portable_docs_012.py -q --no-cov`  
4. **Expect**: SC-001 checklist pass; ADR Status Accepted.

## US2 — Schema validate

```bash
cd assistant
pytest tests/skills/test_validate.py tests/skills/test_discover.py -q
```

- Fixture with empty `required_tools` + full ship fields → **accept**  
- Missing `framework_refs` or bad tool name → **reject** (`invalid_skill` / `invalid_skill_tools`)  
- Discover returns curated ids only and includes new fields in serialized form  

## US3 — Domain ship set offline walk

For each ship-set id in `skills.json`:

1. Read `steps` + `framework_refs` only (no MCP).  
2. Confirm a usable scope/checklist outcome without tools.  
3. Confirm `optional_tools` ⊆ allowlist.  

Ids (target): four upgraded + `skill-user-spec-write` + `skill-gap-analysis-compose` + `skill-mcp-builder-lemo`.

## US4 — Export package

```bash
cd assistant
python -m lemo.application.skills.export
python -m lemo.application.skills.export --check
pytest tests/skills/test_export.py -q --no-cov
```

- `assistant/data/catalogue/skills/<id>/SKILL.md` exists for Domain ship set  
- Drift check: purpose matches JSON (`export_drift` on mismatch)  
- Follow `SKILL.md` offline for one skill  

## US5 — Evals

```bash
pytest tests/evaluation/ -k "trajectory or mcp_readonly or skills_portable" -q
```

- Positive trajectory fixtures pass  
- Fabricate-id negative fails closed  
- ≥5 MCP read-only Qs match answers; no `framework/` writes  

## US6 — Client handoff

1. Open `assistant/docs/handoff-011-skill-invoke.md`.  
2. Confirm refuse table matches [contract](./contracts/skills-portable-contract.md).  
3. Link from `SPECS.md` / `011` tasks US3 note.  
4. Run: `pytest tests/docs/test_skills_portable_docs_012.py -k handoff -q --no-cov`  

## Regression

```bash
# Existing smoke / skills / grounding as used in ship gate
pytest tests/skills/ tests/mcp/ -q
```

**Expect**: SC-008 — prior smoke green; MCP registry has no `run_skill`.

## Out of scope here

- Client UI invoke (`011` US3 implementation)  
- Writing into `framework/`  
- Vendoring upstream MCP Builder skill blobs  

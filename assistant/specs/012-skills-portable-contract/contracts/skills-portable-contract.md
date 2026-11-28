# Contract: Skills portable contract (012)

Extends [`../../005-catalogue-skills/contracts/catalogue-and-skills.md`](../../005-catalogue-skills/contracts/catalogue-and-skills.md).

## Ports (extend SkillsPort)

```text
SkillsPort.get(id) -> SkillEntry | NotFound
SkillsPort.list() -> list[SkillEntry]
SkillsPort.discover(situation_nl, *, top_k=5) -> list[SkillEntry]
SkillsPort.validate(entry) -> (ok, error?)
SkillsPort.load_catalogue(path?) -> list[SkillEntry]  # rejects invalid

# New application use cases (hex application layer; not necessarily new MCP tools)
SkillsExportPort.export_skill(id) -> SkillExportPackage
SkillsExportPort.export_ship_set() -> list[SkillExportPackage]
SkillsExportPort.check_drift() -> DriftReport   # ok | mismatched ids
```

## MCP surface

| Kind | Name | Change |
|------|------|--------|
| tool | `skills_discover` | Response serialization **includes** new SkillEntry contract fields when present |
| tools | existing v0+005/006 set | **Unchanged** — no `run_skill` / `invoke_skill` |
| prompt | `discover_skills_for_situation` | Instruct: follow skill steps; use listed tools only when available; never invent skills |

Normative: MCP registry MUST NOT gain a generic skill-runner tool in this feature.

## Tool allowlist (normative names)

Skill `required_tools` / `optional_tools` / `forbidden_tools` MAY only reference live Lemo tool ids, including at minimum:

`health`, `search_framework`, `explain_topic`, `catalogue_browse`, `catalogue_get_related`, `skills_discover`, `capability_list`, `generate_deliverable`, `validate_deliverable`, `diagnostics`

Unknown names ⇒ `invalid_skill_tools`.

## SkillEntry JSON (ship-set shape)

```json
{
  "id": "skill-codebase-current-state",
  "title": "…",
  "purpose": "…",
  "situations": ["…"],
  "framework_refs": [{"path": "…", "manifest_id": "…"}],
  "evidence_only": true,
  "implements_user_spec_slice": "Assess local product current state for Phase 1 scoping",
  "template_ref": "framework/templates/current-state-assessment.md",
  "required_tools": [],
  "optional_tools": ["search_framework", "explain_topic", "generate_deliverable"],
  "forbidden_tools": [],
  "success_outcome": "…",
  "success_trajectory": "…",
  "recovery": [{"failure": "…", "fix": "…"}],
  "steps": ["…", "…"],
  "inputs": [],
  "outputs": [],
  "prerequisites": []
}
```

## Export layout (Anthropic-shaped)

```text
assistant/data/catalogue/skills/<id>/
  SKILL.md
  reference/
    tool-policy.md          # required/optional/forbidden
    framework-refs.md       # paths/manifest ids (pointers, not framework SoT copy)
    run-modes.md            # MCP / no-tools / symbiosis
  evaluations/              # optional
```

`SKILL.md` MUST be compilable from the JSON entry (thin body: purpose, steps, success, recovery summary).

## Eval contracts

### Trajectory fixture (YAML/JSON under tests)

```text
situation: "…"
expect_skill_ids: ["skill-…"]
expect_required_tools: []
negative: false
```

### MCP read-only eval

Independent Q → single verifiable answer; tools read-only w.r.t. `framework/` (no writes).

## Error codes

| code | When |
|------|------|
| `invalid_skill` | Missing refs / evidence_only / ship-set incompleteness |
| `invalid_skill_tools` | Tool name not on allowlist |
| `export_drift` | Compiled SKILL folder ≠ curated entry |
| `not_found` | Unknown skill id on get/export |

## Client invoke handoff (normative for 011)

| Condition | Expected invoke policy |
|-----------|------------------------|
| Unknown / ungrounded skill | Refuse |
| Required tool listed but unavailable | Refuse (or documented hard fail) |
| `required_tools` empty | Allow steps-only / offline micro-flow |
| Optional tools available | May call for grounding/deliverables |
| Abstain/coverage from prior features | Unchanged — no invent |

## Docs that MUST ship with contract

- `assistant/docs/skills-catalogue.md` — three modes + field table  
- `assistant/docs/adr/ADR-0008-skills-portable-contract.md`  
- `assistant/docs/handoff-011-skill-invoke.md` — Client invoke allow/refuse (012 → 011 US3)  
- MCP capability catalogue note: no run_skill; discover payload extended  

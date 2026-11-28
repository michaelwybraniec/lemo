# Handoff: Client skill invoke (`011` US3) ← Speckit `012`

**Owner of contract/data:** Speckit `012-skills-portable-contract` / AWP `12.x`  
**Owner of Client UX:** Speckit `011-client-workspace-depth` US3  

Skills remain curated playbooks — **do not** add MCP `run_skill`.

## Fields Client must read

From `skills_discover` / catalogue `SkillEntry`:

| Field | Use |
|-------|-----|
| `id`, `title`, `purpose`, `steps` | Micro-flow UI / next action |
| `framework_refs` | Grounding; refuse if empty |
| `required_tools` | Empty ⇒ allow steps-only offline micro-flow |
| `optional_tools` | Call when healthy for search/generate/etc. |
| `forbidden_tools` | Never call |
| `success_outcome` / `success_trajectory` | Done bar for the micro-flow |
| `implements_user_spec_slice` | Scope copy / soft-confirm context |

## Allow / refuse table

| Condition | Invoke policy |
|-----------|----------------|
| Unknown skill id / not in curated catalogue | **Refuse** |
| Missing / empty `framework_refs` | **Refuse** (ungrounded) |
| Non-empty `required_tools` and tool unavailable | **Refuse** (hard fail) |
| `required_tools` empty | **Allow** steps-only / offline micro-flow |
| Optional tools available | May call for grounding/deliverables |
| Abstain / coverage from prior features | **Unchanged** — never invent framework claims |
| Metadata dump only as “success” | **Not allowed** — need ≥1 grounded step |

## Compatibility (if `011` US3 ships before 012 fields)

Until contract fields are present on live skills, Client may keep a **metadata-thin** invoke that still requires framework refs and never invents skills. Prefer consuming full 012 fields when available.

## Links

- Contract: `assistant/specs/012-skills-portable-contract/contracts/skills-portable-contract.md`
- Catalogue docs: [`skills-catalogue.md`](./skills-catalogue.md)
- ADR: [`adr/ADR-0008-skills-portable-contract.md`](./adr/ADR-0008-skills-portable-contract.md)
- Speckit `011` tasks: US3 skill micro-flow

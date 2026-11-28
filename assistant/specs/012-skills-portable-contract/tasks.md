# Tasks: Skills portable contract (012)

**Input**: Design documents from `specs/012-skills-portable-contract/`  
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/, quickstart.md  
**Prior**: `005` catalogue/skills · `006` capabilities/deliverables (**shipped**)  
**Feeds**: `011` US3 Client skill invoke  
**Workflow**: Speckit **defines**; ship with **AWP** (`awp next`) only — no `/speckit-implement`.  
**Rule**: Complete **one user story** before starting the next.  
**Stories**: US1–US6 per `spec.md` implementation order.  
**Tests**: Required for SC-002…SC-008 / quickstart (validate, discover, export drift, trajectory, MCP read-only, regressions).  
**Quality pass**: 2026-11-28 — contiguous IDs, FR/SC coverage matrix, prompt + edge cases + ship-gate wiring filled.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no incomplete dependencies)
- **[Story]**: US1–US6 from spec.md
- Paths under `assistant/` unless noted

## Speckit ↔ AWP map

| Speckit | AWP card | Status |
|---------|----------|--------|
| T001–T003 | define | **done** (specify+plan+tasks 2026-11-28) |
| T004–T010 | **12.0** foundation | **in progress** (`tasks/planned/task-12.0.md`) |
| T011–T017 | **12.1** US1 three-mode contract docs | **planned** |
| T018–T032 | **12.2** US2 SkillEntry fields + validate | **planned** |
| T033–T048 | **12.3** US3 Domain ship set | **planned** |
| T049–T060 | **12.4** US4 Anthropic export | **planned** |
| T061–T074 | **12.5** US5 trajectory + MCP evals | **planned** |
| T075–T081 | **12.6** US6 Client handoff | **planned** |
| T082–T090 | **12.7** polish / SPECS + regression | **planned** |

## FR / SC → task coverage

| Req | Covered by |
|-----|------------|
| FR-001 three-mode docs | T012–T014 |
| FR-002 no run_skill | T007, T014, T086 |
| FR-003 refs + evidence_only | T020, T024, T034 |
| FR-004 ship-set contract fields | T022–T026, T037–T043 |
| FR-005 empty required = offline | T019, T035, T038–T043 |
| FR-006 discover curated + fields | T021, T027, T028, T070 |
| FR-007 Domain ship set + MCP-Builder-Lemo | T037–T045 |
| FR-008 dual packaging | T049–T058 |
| FR-009 MCP Builder process | T013, T043 |
| FR-010 trajectory + MCP eval | T061–T072 |
| FR-011 Client handoff | T075–T079 |
| FR-012 no framework write / no invent | T009, T043, T068, T089 |
| FR-013 tool allowlist | T004–T005, T023, T036 |
| SC-001 | T011, T012, T017 |
| SC-002 | T034–T036, T046 |
| SC-003 | T021, T028 |
| SC-004 | T050–T052, T056 |
| SC-005 | T062–T064, T069 |
| SC-006 | T065–T068, T071 |
| SC-007 | T075–T078 |
| SC-008 | T084–T085 |

**Edge cases (spec):** bad optional tool → T023; export drift → T051; incomplete steps → T020/T025; fabricate skill → T028/T064; general MCP advice → T043 abstain/cite only; 011 before 012 → T079 note.

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Active feature pointer + tasks pack

- [x] T001 Confirm active feature `specs/012-skills-portable-contract` in `assistant/.specify/feature.json`
- [x] T002 Author `assistant/specs/012-skills-portable-contract/{plan,research,data-model,quickstart}.md` + `contracts/skills-portable-contract.md`
- [x] T003 [P] Write `assistant/specs/012-skills-portable-contract/tasks.md` (this file) and keep Speckit ↔ AWP map + FR/SC matrix current

---

## Phase 2: Foundational (AWP **12.0**)

**Purpose**: Tool allowlist + MCP registry guard + constitution path lock  
**⚠️ CRITICAL**: No `framework/` writes; no `run_skill` / `invoke_skill`; skills stay curated playbooks

- [x] T004 Create tool allowlist module `assistant/src/lemo/application/skills/tool_allowlist.py` exporting `ALLOWED_TOOL_IDS` frozenset matching contract (`health`, `search_framework`, `explain_topic`, `catalogue_browse`, `catalogue_get_related`, `skills_discover`, `capability_list`, `generate_deliverable`, `validate_deliverable`, `diagnostics`) plus `assert_tools_allowed(names) -> None` raising on unknown
- [x] T005 [P] Unit test allowlist accept/reject in `assistant/tests/skills/test_tool_allowlist.py`
- [x] T006 [P] Stub ADR `assistant/docs/adr/ADR-0008-skills-portable-contract.md` (Status: Proposed; Context Spec→Skill→Tools; Decision section placeholder for US1)
- [x] T007 [P] Registry guard: assert live MCP tool names exclude `run_skill` and `invoke_skill` in `assistant/tests/mcp/test_no_run_skill.py` (extend `test_catalogue_match.py` or sibling)
- [x] T008 Document foundation constraints (allowlist path + no run_skill) in `assistant/specs/012-skills-portable-contract/quickstart.md` Prerequisites
- [x] T009 [P] Add constitution note to ADR stub: all 012 artifacts under `assistant/` only; `framework/` and `presentation/` untouched
- [x] T010 Smoke-read: confirm `SkillsService` + `assistant/data/catalogue/skills.json` remain SoT entry points — add one-line “SoT” note under ADR stub Related section

**Checkpoint**: Foundation ready — US1 can start

---

## Phase 3: User Story 1 — Three-mode contract docs (Priority: P1) 🎯 MVP

**Goal**: Spec→Skill→Tools and three modes (MCP / no-tools / symbiosis) stated in assistant docs  
**Independent Test**: SC-001 five-bullet checklist on `skills-catalogue.md` + ADR-0008

### Tests

- [ ] T011 [P] [US1] Assert SC-001 phrases present (three modes, Spec→Skill→Tools, offline first-class, skills ≠ MCP tools, symbiosis) in `assistant/tests/docs/test_skills_portable_docs_012.py` reading `assistant/docs/skills-catalogue.md`

### Implementation

- [ ] T012 [US1] Expand `assistant/docs/skills-catalogue.md` with Spec→Skill→Tools, three run modes, offline first-class, skills ≠ MCP tools, symbiosis; cite framework Part III §7 / Part IV §9.3a read-only (no `framework/` edits)
- [ ] T013 [US1] Complete `assistant/docs/adr/ADR-0008-skills-portable-contract.md` (Accepted): research decisions D1–D8 including MCP Builder as process + Domain skill; dual packaging; no run_skill; no `framework/` SoT
- [ ] T014 [P] [US1] Cross-link three modes + “no run_skill” from `assistant/docs/mcp-capability-catalogue.md`
- [ ] T015 [US1] Update SC-001 walkthrough in `assistant/specs/012-skills-portable-contract/quickstart.md` US1
- [ ] T016 [US1] Record OQ 7.6 status in `assistant/specs/OPEN-QUESTIONS.md` (instruction/resource package + discover; not MCP tool-per-skill) without rewriting `base.md` question wording
- [ ] T017 [US1] Add printable SC-001 reviewer checklist subsection to `assistant/docs/skills-catalogue.md` (or linked ADR appendix)

**Checkpoint**: US1 demoable via docs checklist alone

---

## Phase 4: User Story 2 — SkillEntry contract fields + validation (Priority: P1)

**Goal**: Contract fields + allowlist validation; empty `required_tools` ⇒ offline-valid; ship-set gate separate from load validate; discover surfaces fields; prompt updated  
**Independent Test**: validate fixtures; discover ⊆ curated + new fields; invent-id never appears

### Tests

- [ ] T018 [P] [US2] pytest accept offline-valid skill (empty `required_tools`, full ship fields) in `assistant/tests/skills/test_validate.py`
- [ ] T019 [P] [US2] pytest empty `required_tools` does not fail `validate()` in `assistant/tests/skills/test_validate.py`
- [ ] T020 [P] [US2] pytest reject missing `framework_refs` and `evidence_only is not True` in `assistant/tests/skills/test_validate.py`
- [ ] T021 [P] [US2] pytest `skills_discover` returns only curated ids (never invents) in `assistant/tests/skills/test_discover.py`
- [ ] T022 [P] [US2] pytest reject unknown tool name → error containing `invalid_skill_tools` in `assistant/tests/skills/test_validate.py`
- [ ] T023 [P] [US2] pytest reject optional/forbidden tool not on allowlist in `assistant/tests/skills/test_validate.py`
- [ ] T024 [P] [US2] pytest ship-set incompleteness (empty `steps` or missing success/recovery/`implements_user_spec_slice`) fails `validate_ship_set` in `assistant/tests/skills/test_ship_set.py`
- [ ] T025 [P] [US2] pytest `required_tools` ∩ `forbidden_tools` non-empty fails validation in `assistant/tests/skills/test_validate.py`
- [ ] T026 [P] [US2] pytest discover serialization includes contract fields when present in `assistant/tests/skills/test_discover.py`
- [ ] T027 [P] [US2] pytest MCP handler `skills_discover` payload includes new fields via `to_dict` in `assistant/tests/mcp/test_tools.py` (or skills MCP test)

### Implementation

- [ ] T028 [US2] Extend `SkillEntry` in `assistant/src/lemo/domain/catalogue/models.py` with `implements_user_spec_slice: str | None`, `template_ref: str | None`, `required_tools: list[str]`, `optional_tools: list[str]`, `forbidden_tools: list[str]`, `success_outcome: str | None`, `success_trajectory: str | None`, `recovery: list[dict[str, str]] | str | None`, `export_path: str | None` per `data-model.md` (defaults empty lists / None)
- [ ] T029 [US2] Update `SkillEntry.from_dict` / `to_dict` round-trip for new fields in `assistant/src/lemo/domain/catalogue/models.py` (normalize `recovery` list-of-`{failure,fix}` when list)
- [ ] T030 [US2] Extend `SkillsService.validate` in `assistant/src/lemo/application/skills/service.py` to call allowlist + reject required∩forbidden; keep load using `validate` only (not ship-set) so thin legacy entries still load until US3
- [ ] T031 [US2] Add `SkillsService.validate_ship_set` in `assistant/src/lemo/application/skills/service.py` requiring non-empty `steps`, `implements_user_spec_slice`, `success_outcome`, `success_trajectory`, and `recovery`
- [ ] T032 [US2] Update MCP prompt `DISCOVER_SKILLS_FOR_SITUATION` in `assistant/src/lemo/adapters/mcp_stdio/prompts.py`: follow returned skill steps; call listed optional tools only when available; never invent skills; empty required_tools ⇒ checklist OK without tools — and update field table in `assistant/docs/skills-catalogue.md` + quickstart US2

**Checkpoint**: US2 testable; thin skills may load but fail ship-set until US3

---

## Phase 5: User Story 3 — Domain ship-set upgrade + spine skills (Priority: P1)

**Goal**: Four upgraded + User Spec + Gap compose + MCP-Builder-Lemo; all offline-valid; ship-set constant  
**Independent Test**: every ship-set id passes `validate` + `validate_ship_set`; `required_tools == []`

### Tests

- [ ] T033 [P] [US3] pytest every Domain ship-set id passes `validate` + `validate_ship_set` in `assistant/tests/skills/test_ship_set.py`
- [ ] T034 [P] [US3] pytest all ship-set skills have `required_tools == []` in `assistant/tests/skills/test_ship_set.py`
- [ ] T035 [P] [US3] pytest optional/forbidden tool names ⊆ allowlist for ship set in `assistant/tests/skills/test_ship_set.py`
- [ ] T036 [P] [US3] pytest each ship-set skill has ≥1 `framework_refs` with path or manifest_id in `assistant/tests/skills/test_ship_set.py`

### Implementation

- [ ] T037 [US3] Define `DOMAIN_SHIP_SET_IDS` in `assistant/src/lemo/application/skills/ship_set.py` (seven ids) used by tests/export
- [ ] T038 [US3] Upgrade `skill-codebase-current-state` in `assistant/data/catalogue/skills.json` to full contract (slice, tool policy, success outcome/trajectory, recovery list, numbered steps); `required_tools: []`
- [ ] T039 [P] [US3] Upgrade `skill-twelve-dimensions-scan` in `assistant/data/catalogue/skills.json` (non-empty steps + full contract; offline-valid)
- [ ] T040 [P] [US3] Upgrade `skill-implementation-roadmap-phase` in `assistant/data/catalogue/skills.json`
- [ ] T041 [P] [US3] Upgrade `skill-agentic-sdlc-adoption` in `assistant/data/catalogue/skills.json`
- [ ] T042 [US3] Add `skill-user-spec-write` to `assistant/data/catalogue/skills.json` citing `framework/templates/user-spec.md` + Part III §7 paths only; empty required_tools
- [ ] T043 [US3] Add `skill-gap-analysis-compose` to `assistant/data/catalogue/skills.json` with optional `search_framework`/`explain_topic`/`generate_deliverable`/`validate_deliverable`; empty required_tools; steps work without tools
- [ ] T044 [US3] Add `skill-mcp-builder-lemo` to `assistant/data/catalogue/skills.json`: four phases research→implement→review→eval adapted to Lemo hex/MCP docs; empty required_tools; explicitly forbids inventing framework doctrine
- [ ] T045 [US3] Ensure `DOMAIN_SHIP_SET_IDS` matches skills.json entries exactly in `assistant/src/lemo/application/skills/ship_set.py`
- [ ] T046 [US3] Update curated skills table in `assistant/docs/skills-catalogue.md` (seven skills + situations)
- [ ] T047 [US3] Update quickstart US3 id list in `assistant/specs/012-skills-portable-contract/quickstart.md`
- [ ] T048 [US3] Manual offline walk note: for one upgraded skill, steps + refs alone yield checklist — record expected outcome line in `assistant/specs/012-skills-portable-contract/quickstart.md` US3

**Checkpoint**: Domain ship set offline-complete; discover curated-only

---

## Phase 6: User Story 4 — Anthropic dual packaging (Priority: P1)

**Goal**: Compile JSON → `SKILL.md` + `reference/`; drift check; offline folder usable  
**Independent Test**: export ship set; purpose/steps/tool policy match JSON; open `SKILL.md` without server

### Tests

- [ ] T049 [P] [US4] pytest export writes `assistant/data/catalogue/skills/<id>/SKILL.md` for every `DOMAIN_SHIP_SET_IDS` entry in `assistant/tests/skills/test_export.py`
- [ ] T050 [P] [US4] pytest `check_drift` fails when SKILL.md purpose diverges from JSON in `assistant/tests/skills/test_export.py`
- [ ] T051 [P] [US4] pytest `reference/tool-policy.md` lists required/optional/forbidden in `assistant/tests/skills/test_export.py`
- [ ] T052 [P] [US4] pytest `reference/run-modes.md` mentions MCP, no-tools, and symbiosis in `assistant/tests/skills/test_export.py`

### Implementation

- [ ] T053 [US4] Implement `assistant/src/lemo/application/skills/export.py` with `export_skill`, `export_ship_set`, `check_drift` returning structured `export_drift` on mismatch per contract
- [ ] T054 [US4] Render thin `SKILL.md` (purpose, steps, success, recovery summary) + `reference/{tool-policy,framework-refs,run-modes}.md` under `assistant/data/catalogue/skills/<id>/` (pointers to framework paths — do not copy framework bodies as SoT)
- [ ] T055 [US4] Wire module/CLI entry under `assistant/src/lemo/` (e.g. `python -m lemo.skills_export` or documented function) and document exact command in quickstart US4
- [ ] T056 [US4] Generate and commit ship-set exports under `assistant/data/catalogue/skills/`; document regenerate-vs-commit policy in `assistant/docs/adr/ADR-0008-skills-portable-contract.md`
- [ ] T057 [US4] Document dual packaging + progressive load in `assistant/docs/skills-catalogue.md`
- [ ] T058 [US4] Update quickstart US4 in `assistant/specs/012-skills-portable-contract/quickstart.md`
- [ ] T059 [US4] Set `export_path` on ship-set SkillEntry records in `assistant/data/catalogue/skills.json` to relative `skills/<id>/`
- [ ] T060 [P] [US4] Add `.gitkeep` or README under `assistant/data/catalogue/skills/` explaining compiled exports (not hand-edited)

**Checkpoint**: Same skill usable as catalogue entry and Agent Skills folder

---

## Phase 7: User Story 5 — Trajectory + MCP Builder–style evals (Priority: P2)

**Goal**: Trajectory fixtures (id + tool policy + order hint; fabricate negatives) and ≥5 read-only MCP Qs in ship gate; no `framework/` writes  
**Independent Test**: pytest green; negatives fail closed; ship-gate docs list new kinds

### Tests

- [ ] T061 [P] [US5] Add trajectory fixtures under `assistant/tests/evaluation/fixtures/skills_trajectory/` (situation, expect_skill_ids, expect_required_tools, optional expect_top_skill order, negative flag) per contract
- [ ] T062 [P] [US5] pytest positive trajectory cases in `assistant/tests/evaluation/test_skills_trajectory_012.py`
- [ ] T063 [P] [US5] pytest expected top skill / order when fixture specifies `expect_top_skill` in `assistant/tests/evaluation/test_skills_trajectory_012.py`
- [ ] T064 [P] [US5] pytest fabricate-id / invent negative fails closed in `assistant/tests/evaluation/test_skills_trajectory_012.py`
- [ ] T065 [P] [US5] Add ≥5 MCP read-only Q/A fixtures under `assistant/tests/evaluation/fixtures/mcp_readonly_012/`
- [ ] T066 [P] [US5] pytest MCP read-only runner in `assistant/tests/evaluation/test_mcp_readonly_012.py`
- [ ] T067 [P] [US5] pytest MCP read-only path does not modify `framework/` (hash or `assert_framework_readonly`) in `assistant/tests/evaluation/test_mcp_readonly_012.py`

### Implementation

- [ ] T068 [US5] Implement trajectory helper comparing `SkillsService.discover` results to fixture expectations in `assistant/src/lemo/application/skills/trajectory.py` (or `assistant/tests/evaluation/` helper imported by tests)
- [ ] T069 [US5] Extend `assistant/tests/evaluation/test_ship_gate.py` or docs gate list so trajectory + mcp_readonly kinds are part of v1 pytest ship gate
- [ ] T070 [US5] Document new suite kinds in `assistant/docs/evaluation/README.md` (trajectory + mcp_readonly_012)
- [ ] T071 [US5] Optional: add `evaluations/` pointer files under 1–2 folders in `assistant/data/catalogue/skills/<id>/evaluations/` (not a second SoT)
- [ ] T072 [US5] Update quickstart US5 commands in `assistant/specs/012-skills-portable-contract/quickstart.md`
- [ ] T073 [P] [US5] Add one trajectory fixture for `skill-mcp-builder-lemo` situation phrasing in `assistant/tests/evaluation/fixtures/skills_trajectory/`
- [ ] T074 [P] [US5] Add one trajectory fixture for codebase current-state situation in `assistant/tests/evaluation/fixtures/skills_trajectory/`

**Checkpoint**: SC-005 / SC-006 satisfiable via pytest

---

## Phase 8: User Story 6 — Client invoke handoff (Priority: P2)

**Goal**: `011` US3 consumes 012 fields; refuse table documented; no Client UI here  
**Independent Test**: handoff doc + links; refuse table matches contract

### Tests

- [ ] T075 [P] [US6] Doc test: `assistant/docs/handoff-011-skill-invoke.md` exists and contains refuse keywords (unknown skill, required tool, empty required, abstain) in `assistant/tests/docs/test_skills_portable_docs_012.py`

### Implementation

- [ ] T076 [US6] Write `assistant/docs/handoff-011-skill-invoke.md` with field→allow/refuse table matching `contracts/skills-portable-contract.md` (unknown/ungrounded; required tool missing; empty required ⇒ steps-only; optional tools when healthy; abstain/coverage unchanged)
- [ ] T077 [US6] Cross-link from `assistant/specs/SPECS.md` (011↔012) and add note under `assistant/specs/011-client-workspace-depth/tasks.md` Phase 5 US3: consume 012 contract fields / handoff doc
- [ ] T078 [US6] Cross-link from `assistant/docs/skills-catalogue.md` to handoff
- [ ] T079 [US6] Document interim behaviour if `011` US3 ships before 012 fields: metadata-thin invoke only — Compatibility section in `assistant/docs/handoff-011-skill-invoke.md`
- [ ] T080 [US6] Update quickstart US6 in `assistant/specs/012-skills-portable-contract/quickstart.md`
- [ ] T081 [P] [US6] Link handoff from `assistant/specs/012-skills-portable-contract/contracts/skills-portable-contract.md` Client section

**Checkpoint**: `011` US3 can implement without inventing skill semantics

---

## Phase 9: Polish & Cross-Cutting

**Purpose**: Chronology, full regression, SC closeout

- [ ] T082 [P] Confirm `assistant/specs/SPECS.md` lists 012 as Excellent (specify+plan+tasks) and Active notes AWP `12.0`
- [ ] T083 [P] Confirm `assistant/specs/012-skills-portable-contract/spec.md` Status reflects tasks complete / AWP next
- [ ] T084 Run skills + MCP regression from `assistant/`: `pytest tests/skills tests/mcp -q` (record result in `assistant/specs/012-skills-portable-contract/checklists/requirements.md` Notes)
- [ ] T085 Run evaluation + security ship-gate from `assistant/`: `pytest tests/evaluation tests/security -q` (includes new 012 kinds once wired; record in checklist Notes)
- [ ] T086 [P] Final MCP catalogue sync in `assistant/docs/mcp-capability-catalogue.md`: discover payload extended; registry still has no run_skill
- [ ] T087 Walk full `assistant/specs/012-skills-portable-contract/quickstart.md`; record pass/fail in `assistant/specs/012-skills-portable-contract/checklists/requirements.md` Notes
- [ ] T088 [P] Update `assistant/specs/BASE-COVERAGE.md` skills/MCP rows if tracker expects 012 evidence (provisional → shipped notes)
- [ ] T089 [P] Confirm git status shows no modifications under `framework/` or `presentation/` for 012 work
- [ ] T090 Mark AWP map statuses done as cards close; keep Speckit ↔ AWP table current in `assistant/specs/012-skills-portable-contract/tasks.md` each card

---

## Dependencies & Execution Order

### Phase Dependencies

- Setup (Phase 1): **done**
- Foundation **12.0** (T004–T010): **BLOCKS** all stories
- US1 → US2 → US3 → US4 → US5 → US6: **sequential** (one story at a time)
- Polish: after desired stories

### User Story Dependencies

| Story | Depends on | Notes |
|-------|------------|-------|
| US1 | Foundation | Docs/ADR |
| US2 | Foundation (US1 preferred for doc table) | Schema; thin skills may fail ship-set until US3 |
| US3 | US2 (`validate_ship_set`) | |
| US4 | US3 ship set | |
| US5 | US2 + US3 ids | Order + fabricate + MCP Qs |
| US6 | US1 + US2 (prefer US3–4) | Docs only |

### Parallel Opportunities

- Foundation: T005, T006, T007, T009
- US2 tests: T018–T027
- US3 upgrades: T039–T041 after T038 pattern
- US4 tests: T049–T052
- US5 fixtures: T061, T065, T073, T074
- Polish: T082, T083, T086, T088, T089

### Parallel Example: User Story 2 tests

```bash
Task: T018 accept offline-valid — tests/skills/test_validate.py
Task: T020 reject missing refs — tests/skills/test_validate.py
Task: T022 reject bad tools — tests/skills/test_validate.py
Task: T024 ship-set incomplete — tests/skills/test_ship_set.py
Task: T026 discover fields — tests/skills/test_discover.py
```

---

## Implementation Strategy

### MVP

1. **12.0** foundation  
2. **12.1** US1 docs → SC-001  
3. **12.2** US2 schema → enforceable contract  

### Full portable spine

4. **12.3** US3 ship set  
5. **12.4** US4 export  
6. **12.5** US5 evals  
7. **12.6** US6 handoff → richer `011` US3  

### Suggested MVP scope

**US1 + US2** = understandable + enforceable.  
**US3 + US4** = usable Domain set MCP + offline.  
**US5 + US6** = regression + Client consume.

---

## Notes

- Do not invent framework content; cite paths only  
- Empty `required_tools` is required for Domain ship set (offline first-class)  
- `011` Client invoke UI is out of scope  
- Commit after each AWP card / story checkpoint  
- AWP map IDs are contiguous with this file — do not leave phantom ranges  

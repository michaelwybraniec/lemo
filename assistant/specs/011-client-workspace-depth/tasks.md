# Tasks: Client workspace depth (011)

**Input**: Design documents from `specs/011-client-workspace-depth/`  
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/, quickstart.md  
**Prior**: `010` engineering ship\* (`client/public/` + `http_local` + conversation)  
**Workflow**: Speckit **defines**; ship with **AWP** (`awp next`) only — no `/speckit-implement`.  
**Rule**: Complete **one user story** before starting the next.  
**Stories**: US1–US6 per `spec.md` implementation order.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no incomplete dependencies)
- **[Story]**: US1–US6 from spec.md
- Paths under `assistant/` unless noted

## Speckit ↔ AWP map

| Speckit | AWP card | Status |
|---------|----------|--------|
| T001–T003 | define | **done** (specify+plan+tasks 2026-11-28) |
| T010–T019 | **11.0** foundation (journey step defs, schema hooks) | **done** |
| T020–T029 | **11.1** US1 artefact-primary mid-workspace | **done** |
| T030–T049 | **11.2** US2 guided journeys + soft-confirm | **done** |
| T050–T064 | **11.3** US3 skill micro-flow | **done** |
| T065–T079 | **11.4** US4 unknowns in-panel resolve | **done** |
| T080–T094 | **11.5** US5 keyboard + motion | **done** |
| T095–T109 | **11.6** US6 human review kits | **done** |
| T110–T119 | polish / SPECS + 010 VERIFICATION close | **done** |

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Active feature pointer + tasks pack

- [x] T001 Confirm active feature `specs/011-client-workspace-depth` in `assistant/.specify/feature.json`
- [x] T002 Author `assistant/specs/011-client-workspace-depth/{plan,research,data-model,quickstart}.md` + `contracts/client-workspace-depth.md`
- [x] T003 [P] Write `assistant/specs/011-client-workspace-depth/tasks.md` (this file) and keep Speckit ↔ AWP map current

---

## Phase 2: Foundational (AWP **11.0**)

**Purpose**: Shared journey step catalogue + DB hooks used by US2+; no UI story work until done  
**⚠️ CRITICAL**: No `framework/` writes; MCP stdio untouched; retain 010 scope `propose` + mega-cap

- [x] T010 Extract shared journey step definitions (ids `situation|scope|evidence|orient|generate|review`, titles, entry hints, exit criteria codes including `scope_confirmed`) into `assistant/src/lemo/application/conversation/journey_steps.py`
- [x] T011 Wire `ConversationService.start_journey` / `advance_journey` to use `journey_steps.py` metadata (phase label 1–7) in `assistant/src/lemo/application/conversation/service.py`
- [x] T012 [P] Extend `client_journeys` schema for optional `skip_flags_json` / `phase` in `assistant/src/lemo/adapters/sqlite/app_db.py` (nullable; backward compatible)
- [x] T013 [P] Document 011 contract deltas already in `assistant/specs/011-client-workspace-depth/contracts/client-workspace-depth.md` — confirm routes list matches plan
- [x] T014 [P] Add foundation pytest stub `assistant/tests/conversation/test_journey_steps_catalogue.py` asserting Phases 1–7 share the six step ids
- [x] T015 Verify MCP entrypoints unchanged (`lemo-mcp` still present) and 010 smoke still documented in `assistant/specs/011-client-workspace-depth/quickstart.md`

**Checkpoint**: Foundation ready — US1 can start

---

## Phase 3: User Story 1 — Artefact-primary mid-workspace (Priority: P1) 🎯 MVP

**Goal**: After Open workspace, conversation + artefact dominate; map/catalogue/journeys/templates are secondary  
**Independent Test**: Hard-refresh → Open workspace → layout checklist: secondary chrome collapsed; artefact empty-state primary

### Tests

- [x] T020 [P] [US1] Static composition test asserts secondary markers (`lemo-workspace-secondary` or equivalent) in `assistant/tests/http_local/test_composition_sc016.py` (or new `test_workspace_density_011.py`)
- [x] T021 [P] [US1] Tokens/CSS test for mid-workspace rules in `assistant/tests/http_local/test_workspace_density_011.py`

### Implementation

- [x] T022 [US1] Demote `#pane-right` peer sections (map, unknowns, spine, catalogue, journeys, templates, generate) into secondary disclosure in `assistant/client/public/index.html` while keeping ids for a11y/tests
- [x] T023 [US1] CSS for artefact-primary mid-workspace (centre weight, secondary collapsed defaults) in `assistant/client/public/tokens.css`
- [x] T024 [US1] Ensure first-paint rules from 010 remain intact (`lemo-first-paint` / `lemo-workspace-open`) in `assistant/client/public/tokens.css` + `index.html`
- [x] T025 [US1] Optional: default-open Generate only when journey/skill requests it — keep Generate reachable from secondary in `assistant/client/public/js/main.js`
- [x] T026 [US1] Update `assistant/specs/011-client-workspace-depth/quickstart.md` US1 checklist with expected collapsed secondary chrome

**Checkpoint**: US1 independently demoable

---

## Phase 4: User Story 2 — Guided Phase journeys + soft-confirm (Priority: P1)

**Goal**: Phase 1 walks situation → scope soft-confirm → evidence → orient → generate → review; Advance blocked if scope unconfirmed; Phases 2–7 start shared engine  
**Independent Test**: Start P1 → Advance without Accept → blocked; Accept → Advance; exit preserves session; Start P4 shows step chrome

### Tests

- [x] T030 [P] [US2] pytest advance blocked when `scope_state` is `proposed` in `assistant/tests/conversation/test_journey_gates.py`
- [x] T031 [P] [US2] pytest labelled skip allows advance past scope in `assistant/tests/conversation/test_journey_gates.py`
- [x] T032 [P] [US2] HTTP contract: advance returns `scope_unconfirmed` in `assistant/tests/http_local/test_journey_011.py`
- [x] T033 [P] [US2] HTTP: start phases 2–7 return `step` + `step_title` in `assistant/tests/http_local/test_journey_011.py`

### Implementation

- [x] T034 [US2] Implement advance gate: refuse past `scope` unless scope confirmed (`accepted|narrowed|broadened`) or `skip=scope` recorded — `assistant/src/lemo/application/conversation/service.py`
- [x] T035 [US2] Persist `skip_flags_json` when skip used; expose in advance/start responses (`step_title`, `entry_hint`) in `service.py` + `adapters/http_local/routes.py`
- [x] T036 [US2] Enrich GET `/journeys` with `steps_preview` titles in `assistant/src/lemo/adapters/http_local/routes.py`
- [x] T037 [US2] Journey UI: step indicator, Advance, Exit, blocked message in `assistant/client/public/index.html` + `js/main.js` (`#journey-status`)
- [x] T038 [US2] Wire Advance to show `scope_unconfirmed` and scroll to scope actions in `assistant/client/public/js/main.js`
- [x] T039 [US2] Phase-appropriate entry hints for Phases 2–7 in `journey_steps.py` (copy only; same engine)
- [x] T040 [US2] Ensure journey scope changes use `propose` / caps — never silent accept — in journey start helpers `service.py`
- [x] T041 [US2] Mid-exit preserves session: Exit calls `advance_journey(exit=True)` and keeps session id in `main.js`
- [x] T042 [US2] Update quickstart US2 steps in `assistant/specs/011-client-workspace-depth/quickstart.md`

**Checkpoint**: US2 independently demoable; soft-confirm held

---

## Phase 5: User Story 3 — Skill invoke micro-flow (Priority: P1)

**012 consume:** Prefer contract fields + refuse table in `assistant/docs/handoff-011-skill-invoke.md` (Speckit `012` / AWP 12.6). Do not invent `run_skill`.

**Goal**: Curated skill invoke completes ≥1 grounded step or refuses; no metadata-only success  
**Independent Test**: Invoke known skill → `steps_done` visible; bogus id → refuse

### Tests

- [x] T050 [P] [US3] pytest curated skill returns `outcome=step_completed` with nonempty `steps_done` in `assistant/tests/http_local/test_skill_microflow_011.py`
- [x] T051 [P] [US3] pytest unknown skill refuses in `assistant/tests/http_local/test_skill_microflow_011.py`
- [x] T052 [P] [US3] pytest micro-flow does not mark abstain override in `assistant/tests/conversation/test_skill_microflow.py`

### Implementation

- [x] T053 [US3] Replace metadata-only `skill_invoke` with micro-flow orchestrator (situation hint and/or scope `propose` from refs and/or passage open hint) in `assistant/src/lemo/adapters/http_local/routes.py` and/or `application/conversation/service.py`
- [x] T054 [US3] Return contract shape `{outcome, steps_done, next_hint, refuse?}` per `contracts/client-workspace-depth.md`
- [x] T055 [US3] UI: render `steps_done` / `next_hint` / refuse in spine or status after invoke in `assistant/client/public/js/main.js`
- [x] T056 [US3] If scope proposed by skill, show scope card soft-confirm (reuse `showScope`) in `main.js`
- [x] T057 [US3] Quickstart US3 update in `assistant/specs/011-client-workspace-depth/quickstart.md`

**Checkpoint**: US3 independently demoable

---

## Phase 6: User Story 4 — First-class Unknowns resolve (Priority: P2)

**Goal**: Resolve/dismiss in-panel without `window.prompt`; kind badges; debris still filtered  
**Independent Test**: Inline note → user_provided leaves open list; dismiss with reason; empty state explicit

### Tests

- [x] T065 [P] [US4] pytest user_provided requires nonempty note in `assistant/tests/conversation/test_unknown_resolve_011.py`
- [x] T066 [P] [US4] HTTP resolve/dismiss contract in `assistant/tests/http_local/test_unknowns_011.py`
- [x] T067 [P] [US4] Assert list still hides debris (reuse sanitize) in `assistant/tests/conversation/test_unknowns_sanitize.py`

### Implementation

- [x] T068 [US4] Add inline note input + Resolve / Dismiss controls per unknown row in `assistant/client/public/index.html` structure via `main.js` renderer (no `window.prompt`)
- [x] T069 [US4] Enforce note rules in `ConversationService.resolve_unknown` (`user_provided` nonempty; dismiss optional/required reason per FR) in `service.py`
- [x] T070 [US4] Keep kind badges `need-from-you` / `framework-cannot-answer` in `main.js` refreshUnknowns
- [x] T071 [US4] Explicit empty copy only when no open unknowns in `main.js`
- [x] T072 [US4] Quickstart US4 update in `assistant/specs/011-client-workspace-depth/quickstart.md`

**Checkpoint**: US4 independently demoable

---

## Phase 7: User Story 5 — Keyboard path + intentional motion (Priority: P2)

**Goal**: Documented keyboard-only primary path; ≥2 motions; honour reduced-motion  
**Independent Test**: Docs keyboard sequence works; reduced-motion disables non-essential motion

### Tests

- [x] T080 [P] [US5] Static assert motion CSS + `prefers-reduced-motion` rules in `assistant/tests/http_local/test_motion_a11y_011.py`
- [x] T081 [P] [US5] a11y doc checklist presence test or markdown assert in `assistant/tests/http_local/test_a11y_static.py`

### Implementation

- [x] T082 [US5] Add intentional motions (workspace reveal, scope card appear, and/or artefact open) in `assistant/client/public/tokens.css` (+ minimal `main.js` class toggles if needed)
- [x] T083 [US5] Ensure `prefers-reduced-motion` disables those motions in `tokens.css`
- [x] T084 [US5] Document keyboard-only path (situation → Send → Accept scope → Generate/artefact) in `assistant/docs/a11y-client.md`
- [x] T085 [US5] Focus management: after scope propose/accept, move focus to Accept or Generate appropriately in `main.js`
- [x] T086 [US5] Quickstart US5 update in `assistant/specs/011-client-workspace-depth/quickstart.md`

**Checkpoint**: US5 independently demoable

---

## Phase 8: User Story 6 — Human review kits (Priority: P3)

**Goal**: Brand + usability kits published; SPECS/VERIFICATION still mark human gates open until humans run them  
**Independent Test**: Kit files exist and are linked; SPECS does not auto-close SC-007/003/009

### Tests

- [x] T095 [P] [US6] Assert kit files exist from a tiny pytest or checklist in `assistant/tests/http_local/test_human_kits_011.py`

### Implementation

- [x] T096 [P] [US6] Extend/create brand kit score sheet in `assistant/docs/brand-sc007-review.md` (5-reviewer yes/no sheet)
- [x] T097 [P] [US6] Author usability kit `assistant/docs/usability-sc003-sc009-kit.md` (citations, coverage, scope, evidence binding)
- [x] T098 [US6] Link kits from `assistant/specs/010-lemo-client-surface/VERIFICATION.md` and `assistant/specs/011-client-workspace-depth/quickstart.md`
- [x] T099 [US6] Update `assistant/specs/SPECS.md` handoff: kits ready; human gates still open
- [x] T100 [US6] Confirm kits alone do not mark SC-007/003/009 Met in VERIFICATION language

**Checkpoint**: US6 complete (engineering); humans still required for numeric SC

---

## Phase 9: Polish & Cross-Cutting

**Purpose**: Close 011 define/ship loop; protect 010 regressions

- [x] T110 [P] Run `assistant/specs/011-client-workspace-depth/quickstart.md` validation notes into `assistant/specs/011-client-workspace-depth/VERIFICATION.md` (create)
- [x] T111 [P] Regression: `PYTHONPATH=src python -m pytest tests/http_local/ tests/conversation/ -q` green
- [x] T112 [P] Regression: `scripts/smoke_client_010.py` green
- [x] T113 Update `assistant/specs/010-lemo-client-surface/VERIFICATION.md` asterisks → closed or pointed to 011 VERIFICATION evidence
- [x] T114 Update `assistant/specs/SPECS.md` 011 ship status when AWP cards complete
- [x] T115 [P] MCP stdio smoke still passes (`tests/mcp/` as available)

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: Done with define
- **Foundational (Phase 2)**: Blocks all stories
- **US1 → US2 → US3**: Priority P1 sequential recommended (US1 layout first; US2/US3 can parallel after foundation if staffed carefully — prefer sequential for single agent)
- **US4 → US5**: P2 after P1 stories
- **US6**: P3; can parallel with US5 (docs-only)
- **Polish**: After desired stories

### User Story Dependencies

| Story | Depends on |
|-------|------------|
| US1 | Foundation |
| US2 | Foundation (+ benefits from US1 density but independently testable) |
| US3 | Foundation (scope propose from 010) |
| US4 | Foundation (unknowns sanitize from 010) |
| US5 | US1 helpful for focus targets |
| US6 | None beyond docs |

### Parallel Opportunities

- T020–T021, T030–T033, T050–T052, T065–T067, T080–T081, T096–T097 marked [P]
- US6 docs can run parallel to US5 implementation

---

## Parallel Example: User Story 2

```bash
# Tests in parallel:
Task: "pytest journey gates in tests/conversation/test_journey_gates.py"
Task: "HTTP journey 011 in tests/http_local/test_journey_011.py"

# Then sequential implementation: service gate → routes → UI
```

---

## Implementation Strategy

### MVP First (US1 only)

1. Phase 1–2 foundation  
2. Phase 3 US1 mid-workspace density  
3. **STOP** — validate quickstart US1  
4. Then US2 (highest remaining operator value)

### Incremental Delivery

US1 → US2 → US3 → US4 → US5 → US6 → Polish / SPECS

### Notes

- Do not reopen Vite as ship path  
- Do not auto-pass human SC-007/003/009  
- Keep map/journey scope on `propose` + mega-cap  
- Commit after each story checkpoint when shipping via AWP

# Tasks: Knowledge Catalogue and Skills (005)

**Input**: Design documents from `specs/005-catalogue-skills/`  
**Prerequisites**: plan.md, spec.md (clarify complete), research.md, data-model.md, contracts/  
**Design reference**: `assistant/base.md`  
**Workflow**: Speckit **defines**; ship with **AWP** (`awp next`) only — no `/speckit-implement`.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no incomplete dependencies)
- **[Story]**: US1 / US2 / US3 from spec.md
- Include exact file paths

## Speckit ↔ AWP map

| Speckit | AWP card | Status |
|---------|----------|--------|
| T001–T003 | define | done / verify |
| T004–T008, T010–T013 | **5.1** | done |
| T020–T024 | **5.2** | pending |
| T030–T034 | **5.3** | pending |
| T040–T046 | **5.4** | pending |
| Parent rollup | **5.0** | when children done |

Detailed split:
- **5.1** ← T004–T008, T010–T013 (deps, dirs, models/ports/JSON adapter, rebuild concepts+relationships)
- **5.2** ← T020–T024 (browse/related use cases + MCP + inferred label tests)
- **5.3** ← T030–T034 (curated skills load/validate + discover + MCP)
- **5.4** ← T040–T046 (docs §4.4, registry, OQ, SC, RO, handoff)

Clarify locks (2026-11-27): curated skills; JSON+optional SQLite; MANIFEST/`002` rebuild; `type`+`manifest_kind`; Workflow deferred.

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Feature define pack + active feature pointer

- [x] T001 Confirm active feature `specs/005-catalogue-skills` in `assistant/.specify/feature.json`
- [x] T002 Author/refresh `specs/005-catalogue-skills/plan.md`, `research.md`, `data-model.md`, `quickstart.md`, `contracts/catalogue-and-skills.md` (post-clarify 2026-11-27)
- [x] T003 [P] Ensure AWP Phase 4 tasks cite Speckit `005` and `assistant/base.md` under `assistant/agentic-sdlc/backlog-lemo/pro/tasks/planned/` (re-verify after this tasks refresh)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Confirm deps; scaffold catalogue/skills under `lemo/`; JSON store skeleton  
**⚠️ CRITICAL**: No invent; concepts rebuild only from MANIFEST/`002`; skills curated  
**AWP**: **5.1** (start)

- [x] T004 Confirm Speckit `002` inspection + `004` hex/MCP shipped before rebuild/MCP extend
- [x] T005 Create `assistant/src/lemo/{domain/catalogue,application/catalogue,application/skills,adapters/catalogue_json}/` and `assistant/data/catalogue/` per plan
- [x] T006 [P] Define `CatalogueConcept` / `Relationship` / `SkillEntry` models in `assistant/src/lemo/domain/catalogue/` per `data-model.md` (`type` + `manifest_kind`; SkillEntry requires `framework_refs`; no Workflow entity)
- [x] T007 [P] Define `CataloguePort` / `SkillsPort` in `assistant/src/lemo/ports/` per `contracts/catalogue-and-skills.md`
- [x] T008 Implement JSON catalogue adapter in `assistant/src/lemo/adapters/catalogue_json/` for `concepts.json` / `relationships.json` / `skills.json`

**Checkpoint**: Packages + ports + empty JSON store ready; domain still MCP-free

---

## Phase 3: User Story 1 — Rebuild + navigate catalogue (P1) 🎯 MVP slice

**Goal**: Rebuild concepts/relationships; browse/related with labelled inferred edges  
**Independent Test**: Rebuild produces concepts with `source_path` + `manifest_kind`; related inferred labels contain “inferred”  
**AWP**: **5.1** (rebuild) then **5.2** (browse/MCP)

### Rebuild (AWP 5.1)

- [x] T010 [US1] Implement catalogue rebuild from `framework/MANIFEST.json` + `assistant/docs/framework-inspection.md` / `framework-inventory/` writing `assistant/data/catalogue/concepts.json` (map `manifest_kind` → `type` per research table)
- [x] T011 [US1] Emit explicit + evidenced inferred relationships to `assistant/data/catalogue/relationships.json` (`provenance`, `label_for_ui` rules)
- [x] T012 [P] [US1] Add rebuild smoke tests in `assistant/tests/catalogue/test_rebuild.py` (non-empty concepts; sample `source_path`; `seed_blocked` if inspection missing)
- [x] T013 [P] [US1] Wire rebuild entry (CLI or `lemo` composition) in `assistant/src/lemo/` — no writes under `framework/`

### Browse / related + MCP (AWP 5.2)

- [ ] T020 [US1] Implement `CataloguePort.browse` / `get` / `related` use cases in `assistant/src/lemo/application/catalogue/`
- [ ] T021 [US1] Add MCP tools `catalogue_browse` / `catalogue_get_related` + resource `lemo://catalogue/{id}` in `assistant/src/lemo/adapters/mcp_stdio/`
- [ ] T022 [US1] Extend live `TOOL_REGISTRY` / capability catalogue so new tools pass `catalogue_match` CI+health
- [ ] T023 [P] [US1] Tests: inferred edges labelled in `assistant/tests/catalogue/test_related_labels.py`
- [ ] T024 [P] [US1] Tests: browse returns required fields in `assistant/tests/catalogue/test_browse.py`

**Checkpoint**: SC-001/SC-002 demonstrable for catalogue navigation

---

## Phase 4: User Story 2 — Curated skills + discover (P2)

**Goal**: Curated `skills.json`; validate `framework_refs`; discover ranks curated only  
**Independent Test**: Invalid skill rejected; discover ⊆ curated; no fabricated skill ids  
**AWP**: **5.3**

- [ ] T030 [US2] Author/load curated `assistant/data/catalogue/skills.json` (evidence-backed refs only; optional `steps`; no Workflow entity)
- [ ] T031 [US2] Implement `SkillsPort.validate` / `load_catalogue` / `discover` in `assistant/src/lemo/application/skills/` (reuse RetrievalPort for ranking; never create SkillEntry from hits)
- [ ] T032 [US2] Add MCP tool `skills_discover` + prompt `discover_skills_for_situation` in `assistant/src/lemo/adapters/mcp_stdio/`
- [ ] T033 [P] [US2] Tests reject empty `framework_refs` in `assistant/tests/skills/test_validate.py`
- [ ] T034 [P] [US2] Tests discover ⊆ curated in `assistant/tests/skills/test_discover.py`

**Checkpoint**: SC-003 enforceable

---

## Phase 5: User Story 3 — Docs for people/agents (P2)

**Goal**: Human skills catalogue + §4.4 v1 policy; MCP docs aligned  
**Independent Test**: `skills-catalogue.md` states no maintainer gate; MCP catalogue lists new tools only when implemented  
**AWP**: **5.4** (start)

- [ ] T040 [US3] Write `assistant/docs/skills-catalogue.md` with §4.4 v1 (inferred labelled; no maintainer gate)
- [ ] T041 [P] [US3] Align `assistant/docs/mcp-capability-catalogue.md` with live registry (cloud disclosure unchanged)

---

## Phase 6: Polish & Cross-Cutting

**Purpose**: OQ, SC, RO, handoff  
**AWP**: **5.4**

- [ ] T042 Update `assistant/specs/OPEN-QUESTIONS.md` for 4.x / 7.x from ship evidence
- [ ] T043 [P] Meet SC-001–SC-005; tick `specs/005-catalogue-skills/checklists/requirements.md`
- [ ] T044 Confirm `git status -- framework presentation` clean of Phase 4 writes
- [ ] T045 Handoff to Speckit `006` in `specs/SPECS.md`; mark AWP Phase 4 complete; set `feature.json` → `specs/006-capabilities-deliverables` when 5.0–5.4 done
- [ ] T046 [P] ADR for catalogue persistence / type map if ship choices need recording under `assistant/docs/adr/`

---

## Dependencies & Execution Order

- Setup → Foundational → US1 rebuild (5.1) → US1 browse/MCP (5.2) → US2 skills (5.3) → US3 docs + polish (5.4)
- T010 blocks T020; T030 blocks T031–T032; T021/T032 before T022 registry assert

### Parallel Opportunities

- T006 ∥ T007 after T005; T012 ∥ T013; T023 ∥ T024; T033 ∥ T034; T041 ∥ T046

### MVP

Complete **5.1** + **5.2** (rebuild + browse/related) for a demoable catalogue; then **5.3** skills discover.

---

## Implementation Strategy

1. `awp next` on **5.1** — one commit per card
2. Tick Speckit T-ids when the matching AWP card completes
3. Do not dual-run `/speckit-implement`

## Notes

- Clarify locks encoded above; Workflow out of scope
- Plan package paths under `assistant/src/lemo/` (not flat pre-004 `src/application/`)

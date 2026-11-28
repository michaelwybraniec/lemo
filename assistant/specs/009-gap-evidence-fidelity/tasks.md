# Tasks: Gap evidence fidelity (009)

**Input**: Design documents from `specs/009-gap-evidence-fidelity/`  
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/, quickstart.md  
**Design reference**: `assistant/base.md` · UX: `assistant/docs/product-ux.md`  
**Workflow**: Speckit **defines**; ship with **AWP** (`awp next`) only — no `/speckit-implement`.  
**Rule**: Complete **one user story** (and its AWP card) before starting the next.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no incomplete dependencies)
- **[Story]**: US1–US6 from spec.md
- Include exact file paths under `assistant/` (paths relative to monorepo root use `assistant/…`)

## Speckit ↔ AWP map

| Speckit | AWP card | Status |
|---------|----------|--------|
| T001–T003 | define | **done** (specify+plan 2026-11-28) |
| T004–T009 | **9.0** foundation | **done** |
| T010–T016 | **9.1** US1 Dim / packaging mapping | **done** |
| T020–T027 | **9.2** US2 covered vs framework context | **done** |
| T030–T037 | **9.3** US3 depth-2 allowlist | **done** |
| T040–T046 | **9.4** US4 version + in-scope concepts | **done** |
| T050–T056 | **9.5** US5 local-only applicability | **done** |
| T060–T064 | **9.6** US6 operator docs | **done** |
| T070–T074 | polish / SPECS close | after US6 |

Detailed split:
- **9.0** ← T004–T009 (schema + fixtures stubs + mapping constants)
- **9.1** ← T010–T016 (US1 MVP — stop Docker→Dim 12)
- **9.2** ← T020–T027 (US2 export split)
- **9.3** ← T030–T037 (US3 depth ≤ 2)
- **9.4** ← T040–T046 (US4 version/concepts)
- **9.5** ← T050–T056 (US5 N/A)
- **9.6** ← T060–T064 (US6 docs)

Clarify locks (2026-11-28): allowlist depth ≤ 2; no new deliverable type; Docker≠Dim 12; user-reported labelling deferred; full-repo RAG out of scope.

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Feature define pack + active feature pointer

- [x] T001 Confirm active feature `specs/009-gap-evidence-fidelity` in `assistant/.specify/feature.json`
- [x] T002 Author `assistant/specs/009-gap-evidence-fidelity/{plan,research,data-model,quickstart}.md` + `contracts/gap-evidence-fidelity.md`
- [x] T003 [P] Write `assistant/specs/009-gap-evidence-fidelity/tasks.md` (this file) and keep Speckit ↔ AWP map current

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Schema additives and shared fixtures/constants used by US1+  
**⚠️ CRITICAL**: No writes under `framework/` or customer `repo_path`; no full-tree ingest  
**AWP**: **9.0**

- [x] T004 Confirm Speckit `008` repo evidence + `gap_synth` shipped (`assistant/src/lemo/application/repo_evidence/gap_synth.py`, `service.py`)
- [x] T005 [P] Extend `gap_analysis` JSON Schema in `assistant/schemas/deliverables/gap_analysis.schema.json`: add optional `body.framework_context` (array of `{description, framework_refs}`), optional `body.applicability` (array of `{scope, status enum in_scope|unknown|out_of_scope, reason, framework_refs?}`), optional `local_evidence_paths` on `$defs/coveredItem` (`additionalProperties` remains false; additive only)
- [x] T006 [P] Add Dim-mapping constants / helpers module stub in `assistant/src/lemo/application/repo_evidence/mapping.py` (or extend `gap_synth.py` with named helpers) documenting “packaging filenames MUST NOT map to Dim 12 refs” per `data-model.md` DimensionMappingRule
- [x] T007 [P] Create fixture `assistant/tests/fixtures/mono_nested/` (root `README.md` advertising Compose + nested `assistant/docker-compose.yml` and/or nested package README) for US3
- [x] T008 [P] Create fixture `assistant/tests/fixtures/local_only_tool/` (`README.md` stating local stdio / no production deployment) for US5
- [x] T009 Document 009 behaviour stubs in `assistant/docs/mcp-capability-catalogue.md` (covered vs context; Dim 12 mapping) — short; expand in US6

**Checkpoint**: Schema + fixtures ready; generate behaviour unchanged until US1 wired

---

## Phase 3: User Story 1 — Correct Dimension / packaging mapping (Priority: P1) 🎯 MVP

**Goal**: No Docker/compose absence → Dimension 12 gap or recommendation; Dim 12 only for real ops concepts or abstain/unknown  
**Independent Test**: `quickstart.md` US1; fixture without Docker → zero gaps pairing packaging text with Dim 12 refs  
**AWP**: **9.1**

### Tests

- [x] T010 [P] [US1] Unit tests: missing Docker/compose does not emit Dim 12 refs in `assistant/tests/repo_evidence/test_gap_synth_mapping.py`
- [x] T011 [P] [US1] DeliverableService generate test: Dim 12-focused situation + mini_repo without Docker → no packaging→Dim 12 gap in `assistant/tests/deliverables/test_dim12_mapping.py`
- [x] T012 [P] [US1] Assert recommendations do not claim “add Dockerfile to close Dim 12” with Dim 12 refs in `assistant/tests/deliverables/test_dim12_mapping.py`

### Implementation

- [x] T013 [US1] Remove/replace Docker→`REF_DIM_12` gap and related Dim 12 packaging recommendation in `assistant/src/lemo/application/repo_evidence/gap_synth.py` per research R1
- [x] T014 [US1] Ensure Dim 12 language only appears for ownership/monitoring/severity/recover signals (or omit) in `assistant/src/lemo/application/repo_evidence/gap_synth.py` + `mapping.py`
- [x] T015 [US1] Keep packaging “not evidenced” optional only without Dim 12 `framework_refs` (or omit entirely) — document choice in code comment tied to contract § US1
- [x] T016 [US1] Run `assistant/specs/009-gap-evidence-fidelity/quickstart.md` US1; tick acceptance in this file when green

**Checkpoint**: SC-001 demonstrable — **STOP and validate before US2**

---

## Phase 4: User Story 2 — Split repo-covered vs framework context (Priority: P1)

**Goal**: `body.covered` = repo-backed only; retrieval dumps → `body.framework_context`; markdown distinct sections  
**Independent Test**: `quickstart.md` US2; scorecard/phase dump text not under `covered`  
**AWP**: **9.2**  
**Depends on**: US1 (mapping stable) + T005 schema

### Tests

- [x] T020 [P] [US2] Test: generate puts retrieval excerpts in `framework_context`, not `covered`, in `assistant/tests/deliverables/test_framework_context.py`
- [x] T021 [P] [US2] Test: markdown export contains distinct Covered vs Framework context headings in `assistant/tests/deliverables/test_framework_context.py`
- [x] T022 [P] [US2] Test: repo-backed covered items may include `local_evidence_paths` when evidence exists in `assistant/tests/deliverables/test_framework_context.py`

### Implementation

- [x] T023 [US2] Stop appending retrieval hits into `covered` in `assistant/src/lemo/application/deliverables/service.py`; build `framework_context` (cap ≤5; skip glossary) per research R2
- [x] T024 [US2] Attach `local_evidence_paths` on synth covered items in `assistant/src/lemo/application/repo_evidence/gap_synth.py` when claiming product evidence
- [x] T025 [US2] Update `_render_gap_md` in `assistant/src/lemo/application/deliverables/service.py` for `## Covered (repo)` / `## Framework context` (or equivalent distinct headings)
- [x] T026 [US2] Ensure `validate_deliverable` accepts new body fields via updated schema in `assistant/schemas/deliverables/gap_analysis.schema.json`
- [x] T027 [US2] Run `quickstart.md` US2 validation

**Checkpoint**: SC-002 demonstrable

---

## Phase 5: User Story 3 — Deeper allowlisted local evidence (Priority: P1)

**Goal**: Allowlisted basenames at depth 0..2; nested compose/README visible from monorepo root  
**Independent Test**: `quickstart.md` US3 on `mono_nested` → nested path in `local_evidence`; RO attest  
**AWP**: **9.3**  
**Depends on**: T007 fixture

### Tests

- [x] T030 [P] [US3] Unit tests for depth-2 collect + skip dirs in `assistant/tests/repo_evidence/test_allowlist_depth.py`
- [x] T031 [P] [US3] Generate test: `mono_nested` yields nested compose/Dockerfile evidence path in `assistant/tests/deliverables/test_repo_path_depth.py`
- [x] T032 [P] [US3] RO attest: generate does not write under `mono_nested` in `assistant/tests/deliverables/test_repo_path_depth.py`

### Implementation

- [x] T033 [US3] Extend `RepoEvidenceService.collect` in `assistant/src/lemo/application/repo_evidence/service.py` to walk depth 0..2 for allowlisted basenames; relative POSIX `path`; skip `.git`, `node_modules`, `.venv`, `venv`, `__pycache__`, `.tox`, `dist`, `build`, `.cursor`, other `.*` dirs per research R3
- [x] T034 [US3] Preserve symlink-escape → `repo_path_forbidden` for nested symlinks in `assistant/src/lemo/application/repo_evidence/service.py`
- [x] T035 [US3] Update `files_considered` / notes so evidence `note` reflects relative path (not “repo root” only) in `assistant/src/lemo/application/repo_evidence/service.py`
- [x] T036 [US3] Align contract comment / docs stub if allowlist description still says “root only” in `assistant/specs/008-repo-grounded-assessment/contracts/repo-grounded-gap-analysis.md` (add 009 supersession note) or point readers to 009 contract
- [x] T037 [US3] Run `quickstart.md` US3 validation

**Checkpoint**: SC-003 demonstrable

---

## Phase 6: User Story 4 — Framework version and in-scope concepts (Priority: P2)

**Goal**: Real `framework_version` from MANIFEST; `in_scope_concepts` populated when Phase/Dim named  
**Independent Test**: `quickstart.md` US4; version ≠ `unknown`; concepts non-empty for Phase 1 / Dim 12 situation  
**AWP**: **9.4**

### Tests

- [x] T040 [P] [US4] Test: generate sets `framework_version` from MANIFEST when options omit override in `assistant/tests/deliverables/test_framework_version.py`
- [x] T041 [P] [US4] Test: Phase 1 + Dim 12 situation yields non-empty `in_scope_concepts` in `assistant/tests/deliverables/test_in_scope_concepts.py`
- [x] T042 [P] [US4] Test: explicit `options.framework_version` overrides MANIFEST in `assistant/tests/deliverables/test_framework_version.py`

### Implementation

- [x] T043 [US4] Resolve framework version via existing framework reader / `MANIFEST.json` in `assistant/src/lemo/application/deliverables/service.py` (priority: options override → MANIFEST → unknown + grounding note) per research R4
- [x] T044 [US4] Derive `in_scope_concepts` from situation keywords + hit paths (Phase/Dimension) in `assistant/src/lemo/application/deliverables/service.py` (or small helper module under `application/deliverables/`) per research R5
- [x] T045 [US4] When concepts empty after clear Phase/Dim ask + successful retrieval, record explicit empty/abstain note in validation/grounding notes
- [x] T046 [US4] Run `quickstart.md` US4 validation

**Checkpoint**: SC-004 demonstrable

---

## Phase 7: User Story 5 — Applicability / out-of-scope for local-only products (Priority: P2)

**Goal**: Local-only evidence/situation → Dim 12 / Phase 5 `out_of_scope`; no packaging→Dim 12 noise  
**Independent Test**: `quickstart.md` US5 on `local_only_tool`  
**AWP**: **9.5**  
**Depends on**: US1 mapping + T008 fixture + T005 applicability schema

### Tests

- [x] T050 [P] [US5] Unit tests for local-only heuristic in `assistant/tests/repo_evidence/test_applicability.py`
- [x] T051 [P] [US5] Generate test: local_only_tool + Dim 12/Phase 5 situation → applicability out_of_scope in `assistant/tests/deliverables/test_applicability.py`
- [x] T052 [P] [US5] Generate test: production-shaped fixture/situation does not get blanket Dim 12 N/A in `assistant/tests/deliverables/test_applicability.py`

### Implementation

- [x] T053 [US5] Implement applicability helper in `assistant/src/lemo/application/repo_evidence/applicability.py` (`scope`, `status` enum `in_scope|unknown|out_of_scope`, `reason`, optional `framework_refs`) per `data-model.md`
- [x] T054 [US5] Wire applicability into `_generate_gap_analysis` in `assistant/src/lemo/application/deliverables/service.py`; suppress packaging/Dim 12 false gaps when Dim 12/Phase 5 out_of_scope
- [x] T055 [US5] Render applicability section in `_render_gap_md` in `assistant/src/lemo/application/deliverables/service.py`
- [x] T056 [US5] Run `quickstart.md` US5 validation

**Checkpoint**: SC-005 demonstrable

---

## Phase 8: User Story 6 — Operator docs for fidelity behaviour (Priority: P3)

**Goal**: Docs describe depth, covered vs context, Dim 12 mapping, local-only N/A  
**Independent Test**: `quickstart.md` US6 `rg`; matches US1–US5 behaviour  
**AWP**: **9.6**

- [x] T060 [P] [US6] Add fidelity subsection to `assistant/docs/install.md` (evidence depth ≤ 2; covered vs framework context; packaging ≠ Dim 12; local-only N/A)
- [x] T061 [P] [US6] Add short pointer in `assistant/README.md` and/or root `README.md` assessment section
- [x] T062 [US6] Expand `assistant/docs/mcp-capability-catalogue.md` with 009 export fields / mapping rules
- [x] T063 [US6] Unreleased bullet in root `CHANGELOG.md` for gap evidence fidelity
- [x] T064 [US6] Run `quickstart.md` US6 docs smoke + confirm SC-006 checklist note

**Checkpoint**: SC-006 demonstrable

---

## Phase 9: Polish & Cross-Cutting

**Purpose**: Close feature chronology after US1–US6

- [x] T070 [P] Run focused pytest: `assistant/tests/repo_evidence/` + `assistant/tests/deliverables/` (009-related) + 008 regression refuse/path
- [x] T071 Update `assistant/specs/SPECS.md` — queue/ship 009; handoff 008→009; set **Active now**
- [x] T072 [P] Tick OPEN-QUESTIONS / BASE-COVERAGE only if new OQs opened (else N/A note)
- [x] T073 Verify constitution: no `framework/` or fixture writes in tests
- [x] T074 Mark AWP parent rollup when cards `9.1`–`9.6` closed

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: Done
- **Foundational (Phase 2 / 9.0)**: Blocks US1+
- **US1 (9.1)**: MVP — validate before US2
- **US2 (9.2)**: After US1 + schema T005
- **US3 (9.3)**: After T007; independent of US2 code but prefer after US2 for cleaner exports when testing nested evidence
- **US4 (9.4)**: After foundation; can follow US2 (needs generate path)
- **US5 (9.5)**: After US1 + T008; benefits from US2 markdown
- **US6 (9.6)**: After US1–US5 behaviour stable
- **Polish**: After desired stories complete

### User Story Dependencies

```text
T004–T009 (9.0)
    └─→ US1 (9.1) 🎯 MVP
            └─→ US2 (9.2)
                    ├─→ US4 (9.4)
                    └─→ US5 (9.5)  [also needs T008]
         US3 (9.3) after 9.0 + T007; prefer after US2
              └─→ US6 (9.6) after US1–US5
```

### Parallel Opportunities

- T005 ∥ T006 ∥ T007 ∥ T008
- T010 ∥ T011 ∥ T012
- T020 ∥ T021 ∥ T022
- T030 ∥ T031 ∥ T032
- T040 ∥ T041 ∥ T042
- T050 ∥ T051 ∥ T052
- T060 ∥ T061
- Do **not** parallelize across US implementation in one agent session — ship one AWP card at a time

---

## Parallel Example: User Story 1

```bash
# After T004–T009:
# Launch T010–T012 together, then implement T013–T015, then T016 quickstart.
```

---

## Implementation Strategy

### MVP (US1 only)

Ship **9.1**: stop Docker→Dim 12 false gaps. Highest trust fix with smallest surface.

### Incremental delivery

1. **9.0** foundation → **9.1** mapping MVP  
2. **9.2** export honesty  
3. **9.3** deeper evidence  
4. **9.4** provenance fields  
5. **9.5** local-only N/A  
6. **9.6** docs → polish / SPECS

### AWP handoff

After tasks define: add backlog cards **9.0–9.6** under `assistant/agentic-sdlc/`, then `awp next` starting at **9.0**. Do not `/speckit-implement`.

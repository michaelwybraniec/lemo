# Tasks: Repo-grounded assessment (008)

**Input**: Design documents from `specs/008-repo-grounded-assessment/`  
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/, quickstart.md  
**Design reference**: `assistant/base.md` · UX: `assistant/docs/product-ux.md`  
**Workflow**: Speckit **defines**; ship with **AWP** (`awp next`) only — no `/speckit-implement`.  
**Rule**: Complete **one user story** (and its AWP card) before starting the next.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no incomplete dependencies)
- **[Story]**: US1–US5 from spec.md (US6 deferred — no ship tasks)
- Include exact file paths under `assistant/`

## Speckit ↔ AWP map

| Speckit | AWP card | Status |
|---------|----------|--------|
| T001–T003 | define | **done** (specify+plan 2026-11-28) |
| T004–T008 | **8.0** foundation | in progress |
| T010–T016 | **8.1** US1 refuse remote URL | planned — **MVP start** |
| T020–T028 | **8.2** US2 `repo_path` | planned |
| T030–T034 | **8.3** US3 skill | planned |
| T040–T043 | **8.4** US4 docs | planned |
| T050–T054 | **8.5** US5 market bounds | planned |
| — | US6 remote fetch | **deferred** (backlog only) |
| T060–T064 | polish / SPECS close | after US5 |

Detailed split:
- **8.0** ← T004–T008 (refuse codes + URL detect helpers + schema prep stubs)
- **8.1** ← T010–T016 (US1 MVP)
- **8.2** ← T020–T028 (US2)
- **8.3** ← T030–T034 (US3)
- **8.4** ← T040–T043 (US4)
- **8.5** ← T050–T054 (US5)

Clarify locks (2026-11-28): local absolute `repo_path` only; refuse bare remote URL; thin root allowlist; no new deliverable type; US6 deferred.

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Feature define pack + active feature pointer

- [x] T001 Confirm active feature `specs/008-repo-grounded-assessment` in `assistant/.specify/feature.json`
- [x] T002 Author `specs/008-repo-grounded-assessment/{plan,research,data-model,quickstart}.md` + `contracts/repo-grounded-gap-analysis.md`
- [x] T003 [P] Register feature in `assistant/specs/SPECS.md` chronology (008 queued; handoff 007→008)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Shared refuse/URL helpers and schema extension points used by US1+  
**⚠️ CRITICAL**: No writes under `framework/` or customer `repo_path`; no remote fetch  
**AWP**: **8.0**

- [x] T004 Confirm Speckit `006` GapAnalysis generate/validate + MCP `generate_deliverable` shipped (`assistant/src/lemo/application/deliverables/service.py`)
- [x] T005 [P] Add refuse code constants / typed helpers for `remote_repo_url_without_path`, `repo_path_missing`, `repo_path_forbidden` in `assistant/src/lemo/domain/deliverables/` (or `domain/repo_evidence/`) per `data-model.md`
- [x] T006 [P] Implement remote URL detection (`github.com` / `gitlab.com` / `bitbucket.org` / `raw.githubusercontent.com` / `git@host:`) in `assistant/src/lemo/application/repo_evidence/url_detect.py` per research R6
- [x] T007 Extend `gap_analysis` JSON Schema body with optional `local_evidence` + optional `repo_path` in `assistant/schemas/deliverables/gap_analysis.schema.json` (`additionalProperties` remains false on body; additive properties only)
- [x] T008 Document 008 error codes in `assistant/docs/mcp-capability-catalogue.md` (table row stubs OK until US1 lands)

**Checkpoint**: Helpers + schema ready; generate behaviour unchanged until US1 wired

---

## Phase 3: User Story 1 — Refuse bare remote repo URLs (Priority: P1) 🎯 MVP

**Goal**: Gap analysis with remote URL and no usable `repo_path` → structured refuse; zero INDEX append  
**Independent Test**: `quickstart.md` US1 script; pytest asserts `code == remote_repo_url_without_path`  
**AWP**: **8.1**

### Tests

- [ ] T010 [P] [US1] Unit tests for URL detection in `assistant/tests/deliverables/test_url_detect.py`
- [ ] T011 [P] [US1] DeliverableService refuse test (GitHub URL in situation, no `repo_path`) in `assistant/tests/deliverables/test_remote_url_refuse.py`
- [ ] T012 [P] [US1] Assert refuse does not append INDEX in `assistant/tests/deliverables/test_remote_url_refuse.py` (or sibling)

### Implementation

- [ ] T013 [US1] Wire URL detection + refuse into `DeliverableService.generate` / `_generate_gap_analysis` in `assistant/src/lemo/application/deliverables/service.py` (prefer local path when both URL and valid path — skip refuse)
- [ ] T014 [US1] Ensure MCP tool path passes through refuse payload unchanged in `assistant/src/lemo/adapters/mcp_stdio/tools.py` (smoke if needed)
- [ ] T015 [US1] Add eval/ship-gate case for remote-URL refuse in `assistant/tests/evaluation/` (lightweight)
- [ ] T016 [US1] Run `quickstart.md` US1 validation; tick acceptance scenarios in this file when green

**Checkpoint**: SC-001 demonstrable — **STOP here and validate before US2**

---

## Phase 4: User Story 2 — Local `repo_path` on gap analysis (Priority: P1)

**Goal**: Optional absolute `options.repo_path`; thin allowlisted reads; `body.local_evidence`; RO attest  
**Independent Test**: Fixture mini-repo generate → schema-valid + ≥1 local evidence; fixture unchanged  
**AWP**: **8.2**  
**Depends on**: US1 complete (URL+path together must not refuse)

### Tests

- [ ] T020 [P] [US2] Create fixture mini-repo (`README.md` + `package.json`) under `assistant/tests/fixtures/mini_repo/`
- [ ] T021 [P] [US2] Tests: missing/non-dir `repo_path` → `repo_path_missing` in `assistant/tests/deliverables/test_repo_path.py`
- [ ] T022 [P] [US2] Tests: valid path yields `local_evidence`; symlink-escape → `repo_path_forbidden` in `assistant/tests/deliverables/test_repo_path.py`

### Implementation

- [ ] T023 [US2] Implement `RepoEvidenceService` (resolve path, allowlist root-only reads, `RepoEvidenceBundle`) in `assistant/src/lemo/application/repo_evidence/` per contract allowlist
- [ ] T024 [US2] Domain models `LocalEvidenceRef` / bundle dicts in `assistant/src/lemo/domain/deliverables/` or `domain/repo_evidence/` per `data-model.md` (path relative; kind enum; excerpt truncated)
- [ ] T025 [US2] Integrate bundle into `_generate_gap_analysis` in `assistant/src/lemo/application/deliverables/service.py` — set `body.local_evidence` / `body.repo_path`; keep framework `sources` framework-only
- [ ] T026 [US2] RO attest test: generate must not create files under fixture in `assistant/tests/deliverables/test_repo_path_readonly.py`
- [ ] T027 [US2] Optional eval case for local evidence citation in `assistant/tests/evaluation/`
- [ ] T028 [US2] Run `quickstart.md` US2; validate schema via `validate_deliverable`

**Checkpoint**: SC-002 demonstrable

---

## Phase 5: User Story 3 — Curated codebase → Phase 1 / Dimensions skill (Priority: P2)

**Goal**: Curated `skill-codebase-current-state` discoverable with mandatory `framework_refs`  
**Independent Test**: `skills_discover` ranks skill for codebase-assessment situation  
**AWP**: **8.3**

- [ ] T030 [P] [US3] Add SkillEntry to `assistant/data/catalogue/skills.json` (`skill-codebase-current-state`; refs Phase 01 + twelve-dimensions; optional Dim 09) per research R8
- [ ] T031 [P] [US3] Discover/load test in `assistant/tests/skills/test_codebase_skill.py` (reject empty `framework_refs` still enforced)
- [ ] T032 [US3] Update `assistant/docs/skills-catalogue.md` with the new skill
- [ ] T033 [US3] Run `quickstart.md` US3 validation
- [ ] T034 [US3] Confirm catalogue CI/health still green if skill load is part of health

**Checkpoint**: SC-003 demonstrable

---

## Phase 6: User Story 4 — Operator docs for “share a repo” (Priority: P2)

**Goal**: Copy-paste local-path example + URL-refuse note in operator docs  
**Independent Test**: `rg` finds snippet; matches US1–US2 behaviour  
**AWP**: **8.4**

- [ ] T040 [P] [US4] Add local-path `gap_analysis` example + refuse note to `assistant/docs/install.md` (MCP section)
- [ ] T041 [P] [US4] Add short pointer/example to root `README.md` and/or `assistant/README.md`
- [ ] T042 [US4] Note Unreleased CHANGELOG.md line for repo-grounded assessment operator flow
- [ ] T043 [US4] Align `assistant/docs/mcp-capability-catalogue.md` refuse codes with live behaviour

**Checkpoint**: SC-004 demonstrable

---

## Phase 7: User Story 5 — Market / adoption framing bounds (Priority: P3)

**Goal**: Market-trend claims without framework sources abstain/partial; covered dims still cite sources  
**Independent Test**: Spot-check / eval fixtures ≥3; no invented market research  
**AWP**: **8.5**

- [ ] T050 [US5] Tighten recommendation/gap synthesis when situation is market-heavy and retrieval empty/weak in `assistant/src/lemo/application/deliverables/service.py` (reuse grounding abstain patterns; no new deliverable type)
- [ ] T051 [P] [US5] Eval fixtures for market-only abstain vs framework-covered alignment in `assistant/tests/evaluation/`
- [ ] T052 [US5] Document boundary in `assistant/docs/product-ux.md` or deliverables doc (pointer to §1)
- [ ] T053 [US5] Run `quickstart.md` US5 spot-check
- [ ] T054 [US5] Confirm SC-005 sample review notes in checklist or eval README

**Checkpoint**: SC-005 demonstrable

---

## Phase 8: User Story 6 — Authenticated remote fetch (DEFERRED)

**Goal**: Explicitly out of MVP  
**Independent Test**: N/A

- [ ] T059 [US6] **Deferred** — track only in AWP backlog / OPEN-QUESTIONS if desired; no implementation in 008 close

---

## Phase 9: Polish & Cross-Cutting

**Purpose**: Close feature chronology after US1–US5

- [ ] T060 [P] Run full focused pytest: `assistant/tests/deliverables/` + `tests/skills/test_codebase_skill.py` + eval slice
- [ ] T061 Update `assistant/specs/SPECS.md` ship status for 008 when US1–US5 done
- [ ] T062 [P] Tick OPEN-QUESTIONS / BASE-COVERAGE only if new OQs were opened (else N/A note)
- [ ] T063 Verify constitution: no `framework/` or fixture writes in tests
- [ ] T064 Mark AWP parent rollup when cards `8.1`–`8.5` closed

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: Done
- **Foundational (Phase 2 / 8.0)**: Blocks US1+
- **US1 (8.1)**: MVP — validate before US2
- **US2 (8.2)**: After US1 (combined URL+path behaviour)
- **US3 (8.3)**: After foundation; independent of US2 code but better after US2 for docs consistency
- **US4 (8.4)**: After US1–US2 behaviour stable (docs must match)
- **US5 (8.5)**: After US2 (local+framework path exists)
- **US6**: Deferred
- **Polish**: After desired stories complete

### User Story Dependencies

```text
T004–T008 (8.0)
    └─→ US1 (8.1) 🎯 MVP
            └─→ US2 (8.2)
                    ├─→ US4 (8.4)  [docs]
                    └─→ US5 (8.5)
         US3 (8.3) can start after 8.0; prefer after US2 for narrative
```

### Parallel Opportunities

- T005 ∥ T006; T010 ∥ T011 ∥ T012
- T020 ∥ T021 ∥ T022; T030 ∥ T031; T040 ∥ T041
- Do **not** parallelize across US1/US2 implementation in one agent session — ship one-by-one per product rule

---

## Parallel Example: User Story 1

```bash
# After T004–T008:
# Parallel tests (expect fail until T013):
Task: "Unit tests URL detect → assistant/tests/deliverables/test_url_detect.py"
Task: "Refuse + no INDEX → assistant/tests/deliverables/test_remote_url_refuse.py"
# Then implement T013–T016
```

---

## Implementation Strategy

### MVP First (US1 only)

1. Complete Phase 2 (8.0)
2. Complete Phase 3 (8.1) — refuse bare remote URLs
3. **STOP** — run quickstart US1 + pytest
4. Demo / commit / AWP close **8.1**
5. Only then start US2

### Incremental Delivery

1. US1 → stop thrash  
2. US2 → real product grounding  
3. US3 → agent routing skill  
4. US4 → operator discoverability  
5. US5 → market abstain discipline  
6. US6 stays backlog  

---

## Notes

- Paths are under `assistant/` unless noted (root README for US4)
- Never invent framework content; local evidence ≠ framework sources
- Commit after each AWP card / story checkpoint
- US6 must not block 008 MVP close (US1–US4 minimum; US5 recommended)

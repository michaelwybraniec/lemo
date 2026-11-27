# Tasks: Packaging, Security, Diagnostics, QA (007)

**Input**: Design documents from `specs/007-packaging-ops-qa/`  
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
| T001–T003 | define | done |
| T004–T008, T010–T012 | **7.1** | pending |
| T020–T024 | **7.2** | pending |
| T030–T038 | **7.3** | pending |
| T040–T045 | **7.4** | pending |
| T050–T056 | **7.5** | pending |
| Parent rollup | **7.0** | when children done |

Detailed split:
- **7.1** ← T004–T008, T010–T012 (deps, dirs, Docker/Compose RO framework)
- **7.2** ← T020–T024 (native scripts + install.md + document-only Desktop snippet)
- **7.3** ← T030–T038 (security, content-hash local-mod, diagnostics, tag updates, confidential MCP redact)
- **7.4** ← T040–T045 (eval ship gate, catalogue align, OS matrix, 15.6)
- **7.5** ← T050–T056 (OQ 13–18, §20, SC, RO attest, SPECS close)

Clarify locks (2026-11-27): release **tags only**; **content-hash** local-mod; Desktop MCP **document-only**; confidential MCP **redacted**; eval gate = **pytest seeded suite**.

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Feature define pack + active feature pointer

- [x] T001 Confirm active feature `specs/007-packaging-ops-qa` in `assistant/.specify/feature.json`
- [x] T002 Author/refresh `specs/007-packaging-ops-qa/plan.md`, `research.md`, `data-model.md`, `quickstart.md`, `contracts/install-and-security.md` (post-clarify 2026-11-27)
- [x] T003 [P] Ensure AWP Phase 6 tasks cite Speckit `007` and `assistant/base.md` under `assistant/agentic-sdlc/backlog-lemo/pro/tasks/planned/` (re-verify after this tasks refresh)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Confirm `006` shipped; scaffold docker/scripts/docs/ops packages  
**⚠️ CRITICAL**: No framework/presentation writes; tags-only updates; no Desktop config mutation  
**AWP**: **7.1** (start)

- [x] T004 Confirm Speckit `006` capabilities/deliverables + MCP deliverable tools shipped
- [x] T005 Create/verify `assistant/docker/`, `assistant/scripts/`, `assistant/docs/`, `assistant/data/releases/`, `assistant/tests/security/` per plan
- [x] T006 [P] Define `ReleaseManifest` / `ManifestEntry` / `LocalModification` / `InstallationRecord` / `UpdatePreview` in `assistant/src/lemo/domain/ops/` per `data-model.md`
- [x] T007 [P] Define diagnostics/update ports in `assistant/src/lemo/ports/` (or `application/*/ports.py`) per contracts
- [x] T008 Scaffold `assistant/src/lemo/application/{diagnostics,updates}/` and wire stubs in `assistant/src/lemo/main.py`

**Checkpoint**: Structure ready; no silent overwrite path yet

---

## Phase 3: User Story 1 — Install via Docker or native (P1) 🎯 MVP (Docker slice)

**Goal**: Docker/Compose preferred path with host mounts; framework RO  
**Independent Test**: `docker compose config` valid; framework mount RO; data/outputs mountable  
**AWP**: **7.1**

- [x] T010 [US1] Author `assistant/docker/Dockerfile` (app + deps; non-root where practical)
- [x] T011 [US1] Author `assistant/docker/compose.yaml` with mounts for data/outputs/logs and **framework RO**
- [x] T012 [P] [US1] Document Docker path in `assistant/docs/install.md` (compose up, mounts, cloud disclosure pointer)

**Checkpoint**: SC-001 Docker half demonstrable

---

## Phase 4: User Story 1 continued — Native runtime (P1)

**Goal**: First-class non-Docker; document-only Claude Desktop MCP snippet  
**Independent Test**: Follow native install.md dry-run; Desktop snippet present; no installer writes Desktop config  
**AWP**: **7.2**

- [ ] T020 [US1] Author `assistant/scripts/install-macos.sh` per contracts
- [ ] T021 [P] [US1] Author `assistant/scripts/install-linux.sh` per contracts
- [ ] T022 [P] [US1] Author `assistant/scripts/install-windows.ps1` (+ WSL2 notes) per contracts
- [ ] T023 [US1] Complete native path + parity notes in `assistant/docs/install.md`
- [ ] T024 [US1] Add **document-only** Claude Desktop MCP stdio snippet to `assistant/docs/install.md` (clarify: no auto-register)

**Checkpoint**: SC-001 both paths + Desktop document-only

---

## Phase 5: User Story 2 — Secure defaults + diagnostics + local-mod updates (P1)

**Goal**: RO allowlist, scrubbing, content-hash local-mod vs pinned tag, diagnostics, non-destructive update, confidential MCP redact  
**Independent Test**: diagnostics shows tag + mods without git; update preview requires confirm; confidential INDEX redacted  
**AWP**: **7.3**

- [ ] T030 [US2] Implement content-hash inventory vs `ReleaseManifest` in `assistant/src/lemo/application/updates/` (no git required)
- [ ] T031 [US2] Implement release-tag pin + `UpdatePreview` (tags only; never silent overwrite; optional backup when mods) in `assistant/src/lemo/application/updates/`
- [ ] T032 [US2] Enforce framework RO allowlist + secret scrubbing for logs/diagnostics in `assistant/src/lemo/` (+ config defaults per data-model)
- [ ] T033 [US2] Implement `DiagnosticReport` service extending HealthReport in `assistant/src/lemo/application/diagnostics/`
- [ ] T034 [US2] MCP tool `diagnostics` (or extend `health`) + registry/`IMPLEMENTED_TOOLS` + `docs/mcp-capability-catalogue.md`
- [ ] T035 [US2] Redact `sensitivity=confidential` on MCP outputs index/listings (id/type/sensitivity only) in `assistant/src/lemo/adapters/mcp_stdio/` + `outputs_fs` view
- [ ] T036 [P] [US2] Tests: content-hash local-mod + update preview confirm in `assistant/tests/security/` or `tests/ops/`
- [ ] T037 [P] [US2] Tests: framework write-deny + secret scrub in `assistant/tests/security/`
- [ ] T038 [P] [US2] Tests: confidential MCP redaction in `assistant/tests/mcp/` or `tests/security/`

**Checkpoint**: SC-002, SC-004 redact, SC-005

---

## Phase 6: User Story 3 — Eval suite + aligned docs (P1)

**Goal**: Pytest seeded eval ship gate; catalogue match; OS matrix; 15.6  
**Independent Test**: pytest evaluation green (incl. abstain); install.md has OS matrix + 15.6 + disclosure  
**AWP**: **7.4**

- [ ] T040 [US3] Expand `assistant/tests/evaluation/` seeded cases: retrieval, grounding, abstain, deliverable, security (clarify: pytest = ship gate)
- [ ] T041 [US3] Align `assistant/docs/mcp-capability-catalogue.md` to live registry (incl. diagnostics if added)
- [ ] T042 [US3] Record OS smoke matrix (actual notes only) in `assistant/docs/install.md`
- [ ] T043 [US3] Document **15.6 local LLM not required** + Anthropic cloud disclosure in `assistant/docs/install.md` (and security notes if separate)
- [ ] T044 [P] [US3] Update `assistant/docs/evaluation/README.md` for ship-gate suite kinds
- [ ] T045 [P] [US3] Write `assistant/docs/security.md` (or install section) covering allowlist, scrubbing, confidential redaction

**Checkpoint**: SC-001 matrix, SC-003, SC-004 catalogue

---

## Phase 7: Polish & Cross-Cutting

**Purpose**: OQ, §20, SC checklist, RO attest, handoff  
**AWP**: **7.5**

- [ ] T050 Update `assistant/specs/OPEN-QUESTIONS.md` for 13.x–18.x from ship evidence
- [ ] T051 Tick `assistant/base.md` §20 only where evidence exists (13–18 items)
- [ ] T052 [P] Meet SC-001–SC-005; tick `specs/007-packaging-ops-qa/checklists/requirements.md`
- [ ] T053 Confirm `git status -- framework presentation` clean (no Lemo writes)
- [ ] T054 [P] Write ADR if needed under `assistant/docs/adr/` (e.g. update channel + content-hash) — skip only if research+contracts suffice and noted in SPECS
- [ ] T055 Update `assistant/specs/SPECS.md` + `BASE-COVERAGE.md` for `007` shipped; set `feature.json` mode complete / next n/a
- [ ] T056 Mark AWP Phase 6 parent **7.0** complete when 7.1–7.5 done

---

## Dependencies & Execution Order

- Setup → Foundational (7.1 start) → US1 Docker (7.1) → US1 Native (7.2) → US2 security/diagnostics/update (7.3) → US3 eval/docs (7.4) → Polish (7.5)
- T004 blocks ship work; T006/T030 block update preview; T035 after INDEX exists (006); T040 before SC-003

### Parallel Opportunities

- T006 ∥ T007; T020∥T021∥T022; T036∥T037∥T038; T044∥T045; T052∥T054

### MVP

Complete **7.1** Docker + **7.2** native docs/snippet, then **7.3** diagnostics/local-mod for demoable ops.

---

## Implementation Strategy

1. `awp next` on **7.1** — one commit per card
2. Tick Speckit T-ids when the matching AWP card completes
3. Do not dual-run `/speckit-implement`

## Notes

- Speckit defines; AWP ships
- Clarify: tags-only updates; content-hash local-mod; Desktop document-only; confidential redacted on MCP; pytest eval gate

# Tasks: Lemo Client Surface (010)

**Input**: Design documents from `specs/010-lemo-client-surface/`  
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/, quickstart.md  
**Design reference**: `assistant/base.md` · UX: `assistant/docs/product-ux.md` · Visual: `contracts/design-system.md`  
**Workflow**: Speckit **defines**; ship with **AWP** (`awp next`) only — no `/speckit-implement`.  
**Rule**: Complete **one user story** (and its AWP card) before starting the next.  
**Stories**: US1–US41 per `spec.md` implementation order.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no incomplete dependencies)
- **[Story]**: US1–US41 from spec.md
- Paths under `assistant/` unless noted

## Speckit ↔ AWP map

| Speckit | AWP card | Status |
|---------|----------|--------|
| T001–T003 | define | **done** (specify+plan+tasks 2026-11-28) |
| T010–T029 | **10.0** foundation + US41 tokens | **done** |
| T030–T039 | **10.1** US1 shell | **done** |
| T040–T049 | **10.2** US2 scope | backend **done** |
| T050–T059 | **10.3** US3 grounding | **done** |
| T060–T069 | **10.4** US8 working memory | **done** |
| T070–T079 | **10.5** US12 presentation level | **done** |
| T080–T089 | **10.6** US4 artefact pane | **done** |
| T090–T099 | **10.7** US10 split view | **done** |
| T100–T109 | **10.8** US11 unknowns | **done** |
| T110–T119 | **10.9** US9 orientation map | **done** |
| T120–T129 | **10.10** US5 catalogue/skills | **done** |
| T130–T139 | **10.11** US6 local assessment | **done** |
| T140–T149 | **10.12** US13 Phase 1 journey | **done** |
| T150–T159 | **10.13** US14 Working Context | **done** |
| T160–T169 | **10.14** US15 agent packet | **done** |
| T170–T179 | **10.15** US16 capability spine | **done** |
| T180–T189 | **10.16** US7 sessions/outputs/trust | **done** |
| T190–T199 | **10.17** US17 composition lock | **done** |
| T200–T209 | **10.18** US24 first-run | **done** |
| T210–T219 | **10.19** US25 autosave | **done** |
| T220–T229 | **10.20** US18 passage viewer | **done** |
| T230–T239 | **10.21** US19 glossary | **done** |
| T240–T249 | **10.22** US20 templates | **done** |
| T250–T259 | **10.23** US21 attachments | **done** |
| T260–T269 | **10.24** US22 compare | **done** |
| T270–T279 | **10.25** US23 PDF/print | **done** |
| T280–T289 | **10.26** US26 egress audit | **done** |
| T290–T299 | **10.27** US27 command palette | **done** |
| T300–T309 | **10.28** US28 skill invoke | **done** |
| T310–T319 | **10.29** US29 feedback | **done** |
| T320–T329 | **10.30** US30 journeys 2–7 | **done** |
| T330–T339 | **10.31** US31 packet import | **done** |
| T340–T349 | **10.32** US32 backup/restore | **done** |
| T350–T359 | **10.33** US33 ops UI | **done** |
| T360–T369 | **10.34** US34 multi-product | **done** |
| T370–T379 | **10.35** US35 confidential banner | **done** |
| T380–T389 | **10.36** US36 notify | **done** |
| T390–T399 | **10.37** US37 find/pin | **done** |
| T400–T409 | **10.38** US38 unlocked panes | **done** |
| T410–T419 | **10.39** US39 a11y baseline | **done** |
| T420–T439 | **10.40** US40 Model/subscriptions | **done** |
| T440–T449 | **10.41** US41 design system complete + polish | **done** |
| T450–T459 | polish / SPECS close | after US41 |

**Clarify locks**: `assistant/client/`; localhost HTTP; three LLM lanes (Cursor host · API · local) + paste config; minimal white border-first design system; MCP unchanged; no `011` split.

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Active feature pointer + tasks pack

- [x] T001 Confirm active feature `specs/010-lemo-client-surface` in `assistant/.specify/feature.json`
- [x] T002 Author `assistant/specs/010-lemo-client-surface/{plan,research,data-model,quickstart}.md` + contracts
- [x] T003 [P] Write `assistant/specs/010-lemo-client-surface/tasks.md` (this file) and keep Speckit ↔ AWP map current

---

## Phase 2: Foundational (AWP **10.0**) + Design tokens (US41 start)

**Purpose**: HTTP adapter skeleton, Vite client scaffold, design tokens, session DB stub, `lemo-client` entry — **BLOCKS** story UI work  
**⚠️ CRITICAL**: Bind `127.0.0.1` only; no `framework/` writes; MCP stdio untouched

- [x] T010 Confirm hex composition root `assistant/src/lemo/main.py` can wire new adapters without MCP coupling
- [x] T011 [P] Add optional deps / extras for HTTP server (`client` = starlette+uvicorn) in `assistant/pyproject.toml`
- [x] T012 [P] Scaffold `assistant/src/lemo/adapters/http_local/` — health GET `/health`
- [x] T013 [P] Scaffold full Vite + React + TS (`vite.config.ts`, `index.html`, `src/main.tsx`) — package.json + shell started; finish Vite entry next
- [x] T014 [P] [US41] Design tokens in `assistant/client/public/tokens.css` + `assistant/client/design-system.md`
- [x] T015 [P] [US41] Base UI primitives `Button`, `Input`, `Pane` under `assistant/client/src/ui/`
- [x] T016 Wire static serve from `http_local` (public/ until Vite dist)
- [x] T017 Add console script `lemo-client` in `assistant/pyproject.toml`
- [x] T018 Extend `app_db.py` with `client_sessions` / `client_messages`
- [x] T019 [P] Stub `application/conversation/` — session create/list
- [x] T020 [P] Draft `assistant/docs/adr/ADR-0007-lemo-client-surface.md`
- [x] T021 [P] pytest `assistant/tests/http_local/test_health.py`
- [x] T022 [P] Document cold start stub in `assistant/docs/install.md`
- [x] T023 Verify MCP entrypoint unchanged (`lemo-mcp` still in pyproject)
- [x] T024 Favicon/logo in `assistant/client/public/`
- [x] T025 First-viewport shell placeholder in `assistant/client/src/shell/AppShell.tsx` + public index.html

**Checkpoint**: `lemo-client` serves white shell + `/health`; tokens present; MCP intact

---

## Phase 3: US1 — Conversation shell (AWP **10.1**)

**Goal**: Situation entry + readable reply path; unreachable runtime UX  
**Independent Test**: `quickstart.md` US1

- [x] T030 [P] [US1] pytest conversation turn / HTTP POST messages in `assistant/tests/http_local/test_sessions.py`
- [x] T031 [US1] Session create + message turn in `application/conversation/service.py` via ExplainService + prose formatter
- [x] T032 [US1] HTTP routes POST `/sessions`, POST `/sessions/{id}/messages` in `adapters/http_local/`
- [x] T033 [US1] Client UI in `assistant/client/public/` — chat within multi-pane shell (`index.html` + `js/main.js`)
- [x] T034 [US1] Unreachable / framework banner via `/health` in `public/app.js`
- [x] T035 [US1] Tests green; reply is prose not raw JSON

**Checkpoint**: Can open Client, send situation, get readable reply or clear failure

---

## Phase 4: US2 — Scope confirm (AWP **10.2**)

- [x] T040 [P] [US2] Tests for scope propose/accept/narrow/broaden in `assistant/tests/conversation/test_scope.py`
- [x] T041 [US2] Scope state machine + DTO in conversation service; persist `scope_json`
- [x] T042 [US2] HTTP POST `/sessions/{id}/scope`
- [x] T043 [US2] Scope card UI `assistant/client/public/` (accept/narrow/broaden; API degrades until POST scope)
- [x] T044 [US2] Quickstart US2

---

## Phase 5: US3 — Grounding chrome (AWP **10.3**)

- [x] T050 [P] [US3] Abstain/covered/partial fixture tests in `assistant/tests/conversation/test_grounding_chrome.py`
- [x] T051 [US3] Map GroundingResult → GroundedAnswerView in conversation layer
- [x] T052 [US3] Coverage badge + citations panel UI `assistant/client/public/js/main.js`
- [x] T053 [US3] Eval set ≥10 questions hook/docs for SC-002 under `assistant/tests/evaluation/` or docs
- [x] T054 [US3] Quickstart US3

---

## Phase 6: US8 — Working memory (AWP **10.4**)

- [x] T060 [P] [US8] GET `/sessions/{id}/memory` + tests
- [x] T061 [US8] WorkingMemorySnapshot builder
- [x] T062 [US8] Memory strip UI `assistant/client/public/`
- [x] T063 [US8] Quickstart US8

---

## Phase 7: US12 — Presentation level (AWP **10.5**)

- [x] T070 [P] [US12] POST presentation_level + tests
- [x] T071 [US12] Sticky level on session; apply to turn options
- [x] T072 [US12] Control UI `assistant/client/public/` (5 presentation levels)
- [x] T073 [US12] Quickstart US12

---

## Phase 8: US4 — Artefact pane (AWP **10.6**) — prefer after 009

- [x] T080 [P] [US4] Generate deliverable via HTTP + SSE progress tests
- [x] T081 [US4] Wire generate_deliverable GapAnalysis; refuse disabled types
- [x] T082 [US4] Artefact pane MD + Mermaid fallback `assistant/client/public/js/`
- [x] T083 [US4] Quickstart US4

---

## Phase 9: US10 — Framework|Product|Unknown (AWP **10.7**)

- [x] T090 [P] [US10] EvidenceSplitView builder + GET `/sessions/{id}/split` tests
- [x] T091 [US10] Split UI `assistant/client/public/`
- [x] T092 [US10] Quickstart US10

---

## Phase 10: US11 — Unknowns (AWP **10.8**)

- [x] T100 [P] [US11] client_unknowns table + API tests
- [x] T101 [US11] Unknowns panel UI `assistant/client/public/`
- [x] T102 [US11] Quickstart US11

---

## Phase 11: US9 — Orientation map (AWP **10.9**)

- [x] T110 [P] [US9] Map state from scope/concepts + GET map tests
- [x] T111 [US9] 12×7 map UI `assistant/client/public/` (no invented %)
- [x] T112 [US9] Quickstart US9

---

## Phase 12: US5 — Catalogue & skills (AWP **10.10**)

- [x] T120 [P] [US5] HTTP catalogue/skills wrappers + tests
- [x] T121 [US5] Catalogue + skills UI `assistant/client/public/`
- [x] T122 [US5] Quickstart US5

---

## Phase 13: US6 — Local assessment (AWP **10.11**)

- [x] T130 [P] [US6] repo_path bind/refuse HTTP tests
- [x] T131 [US6] Assessment UI (repo path + products) `assistant/client/public/`
- [x] T132 [US6] Quickstart US6

---

## Phase 14: US13 — Phase 1 journey (AWP **10.12**)

- [x] T140 [P] [US13] Journey table + advance/exit API tests
- [x] T141 [US13] Phase 1 journey UI `assistant/client/public/`
- [x] T142 [US13] Quickstart US13

---

## Phase 15: US14 — Working Context (AWP **10.13**)

- [x] T150 [P] [US14] working_contexts CRUD + tests
- [x] T151 [US14] Contexts UI `assistant/client/public/`
- [x] T152 [US14] Quickstart US14

---

## Phase 16: US15 — Agent packet (AWP **10.14**)

- [x] T160 [P] [US15] GET agent_packet + tests
- [x] T161 [US15] Agent packet copy UI `assistant/client/public/`
- [x] T162 [US15] Quickstart US15

---

## Phase 17: US16 — Capability spine (AWP **10.15**)

- [x] T170 [P] [US16] GET spine from capability_list + tests
- [x] T171 [US16] Spine UI `assistant/client/public/`
- [x] T172 [US16] Quickstart US16

---

## Phase 18: US7 — Sessions / outputs / trust (AWP **10.16**)

- [x] T180 [P] [US7] History + outputs index HTTP + tests
- [x] T181 [US7] Sessions + outputs + disclosure UI `assistant/client/public/`
- [x] T182 [US7] Expand `assistant/docs/install.md` Client + MCP coexistence
- [x] T183 [US7] Quickstart US7

---

## Phase 19: US17 — Composition lock (AWP **10.17**)

- [x] T190 [US17] Multi-pane composition in `assistant/client/public/index.html` (+ README smoke)
- [x] T191 [US17] SC-016 checklist in quickstart; fail chat-only
- [x] T192 [US17] Brand SC-007 review notes template in docs

---

## Phase 20: US24 — First-run (AWP **10.18**)

- [x] T200 [P] [US24] GET `/setup` checklist + tests
- [x] T201 [US24] Setup UI banner `assistant/client/public/`
- [x] T202 [US24] Quickstart US24

---

## Phase 21: US25 — Autosave (AWP **10.19**)

- [x] T210 [P] [US25] Drafts API + tests
- [x] T211 [US25] Autosave/restore UI `assistant/client/public/`
- [x] T212 [US25] Quickstart US25

---

## Phase 22: US18 — Passage viewer (AWP **10.20**)

- [x] T220 [P] [US18] GET framework passage RO + tests
- [x] T221 [US18] Passage viewer dialog `assistant/client/public/`
- [x] T222 [US18] Quickstart US18

---

## Phase 23: US19 — Glossary (AWP **10.21**)

- [x] T230 [P] [US19] GET glossary term + tests
- [x] T231 [US19] Glossary tip on selection `assistant/client/public/`
- [x] T232 [US19] Quickstart US19

---

## Phase 24: US20 — Templates (AWP **10.22**)

- [x] T240 [P] [US20] Templates list/start + tests
- [x] T241 [US20] Templates gallery `assistant/client/public/`
- [x] T242 [US20] Quickstart US20

---

## Phase 25: US21 — Attachments (AWP **10.23**)

- [x] T250 [P] [US21] Attachments API + allowlist tests
- [x] T251 [US21] Attachments UI `assistant/client/public/`
- [x] T252 [US21] Quickstart US21

---

## Phase 26: US22 — Compare (AWP **10.24**)

- [x] T260 [P] [US22] Compare API + tests
- [x] T261 [US22] Compare UI `assistant/client/public/`
- [x] T262 [US22] Quickstart US22

---

## Phase 27: US23 — PDF/print (AWP **10.25**)

- [x] T270 [P] [US23] Export PDF/print endpoint + tests
- [x] T271 [US23] PDF/print export actions `assistant/client/public/`
- [x] T272 [US23] Quickstart US23

---

## Phase 28: US26 — Egress audit (AWP **10.26**)

- [x] T280 [P] [US26] Audit store + GET tests
- [x] T281 [US26] Egress audit in settings `assistant/client/public/`
- [x] T282 [US26] Quickstart US26

---

## Phase 29: US27 — Command palette (AWP **10.27**)

- [x] T290 [P] [US27] Palette actions registry + tests
- [x] T291 [US27] Command palette (⌘K) `assistant/client/public/`
- [x] T292 [US27] Quickstart US27

---

## Phase 30: US28 — Skill invoke (AWP **10.28**)

- [x] T300 [P] [US28] Invoke API + refuse tests
- [x] T301 [US28] Skill invoke affordance `assistant/client/public/`
- [x] T302 [US28] Quickstart US28

---

## Phase 31: US29 — Feedback (AWP **10.29**)

- [x] T310 [P] [US29] Feedback store + export tests
- [x] T311 [US29] Feedback thumbs `assistant/client/public/`
- [x] T312 [US29] Quickstart US29

---

## Phase 32: US30 — Journeys 2–7 (AWP **10.30**)

- [x] T320 [P] [US30] Journey catalogue Phases 1–7 + tests
- [x] T321 [US30] Journey picker (phases 1–7) `assistant/client/public/`
- [x] T322 [US30] Quickstart US30

---

## Phase 33: US31 — Packet import (AWP **10.31**)

- [x] T330 [P] [US31] POST `/packets/import` + tests
- [x] T331 [US31] Packet import UI `assistant/client/public/`
- [x] T332 [US31] Quickstart US31

---

## Phase 34: US32 — Backup/restore (AWP **10.32**)

- [x] T340 [P] [US32] Backup/restore API + tests (no framework tree)
- [x] T341 [US32] Backup UI in settings `assistant/client/public/`
- [x] T342 [US32] Quickstart US32

---

## Phase 35: US33 — Ops UI (AWP **10.33**)

- [x] T350 [P] [US33] Reindex/update-check API wrapping 007 semantics + tests
- [x] T351 [US33] Ops reindex/update-check UI `assistant/client/public/`
- [x] T352 [US33] Quickstart US33

---

## Phase 36: US34 — Multi-product (AWP **10.34**)

- [x] T360 [P] [US34] Product bindings API + tests
- [x] T361 [US34] Multi-product binds UI `assistant/client/public/`
- [x] T362 [US34] Quickstart US34

---

## Phase 37: US35 — Confidential banner (AWP **10.35**)

- [x] T370 [P] [US35] Sensitivity toggle + export confirm tests
- [x] T371 [US35] Confidential banner UI `assistant/client/public/`
- [x] T372 [US35] Quickstart US35

---

## Phase 38: US36 — Notify (AWP **10.36**)

- [x] T380 [P] [US36] Completion state + opt-in notify tests
- [x] T381 [US36] Notify toggle + optional Notification API `assistant/client/public/`
- [x] T382 [US36] Quickstart US36

---

## Phase 39: US37 — Find/pin (AWP **10.37**)

- [x] T390 [P] [US37] Find + pins API/tests
- [x] T391 [US37] Find/pin UI `assistant/client/public/`
- [x] T392 [US37] Quickstart US37

---

## Phase 40: US38 — Unlocked panes (AWP **10.38**)

- [x] T400 [P] [US38] Generic artefact generate path by matrix type + refuse tests
- [x] T401 [US38] Generate deliverable affordance when matrix enables `assistant/client/public/`
- [x] T402 [US38] Quickstart US38

---

## Phase 41: US39 — A11y baseline (AWP **10.39**)

- [x] T410 [P] [US39] Keyboard path + axe/contrast checklist automation or doc gate
- [x] T411 [US39] Accessible names for coverage/confidential/soft-confirm
- [x] T412 [US39] Quickstart US39 / SC-039

---

## Phase 42: US40 — Model / subscriptions (AWP **10.40**)

**Goal**: Three lanes Cursor · API · local + paste config  
**Independent Test**: `quickstart.md` US24/US40 section

- [x] T420 [P] [US40] LLM profile store + lane + presets API tests in `assistant/tests/http_local/test_llm_settings.py`
- [x] T421 [US40] Implement settings routes (profiles, lane, paste, templates, cursor snippet, handoff) per `contracts/lemo-client-surface.md`
- [x] T422 [US40] `LlmPort` outbound adapter(s) for Anthropic/OpenAI/compatible; never override abstain
- [x] T423 [US40] Settings UI `assistant/client/public/` — three lanes + paste + handoff + egress
- [x] T424 [US40] Continue-in-Cursor handoff packet + MCP snippet
- [x] T425 [US40] Egress audit hook when API/local LLM used
- [x] T426 [US40] Quickstart US40; honesty copy no cookie SSO

---

## Phase 43: US41 complete + Polish (AWP **10.41**)

- [x] T440 [US41] Complete component catalogue vs `contracts/design-system.md`; purge one-off styles
- [x] T441 [P] Visual SC-041 checklist pass (white, borders, logo, favicon, no purple/glass default)
- [x] T442 [P] Finalize ADR-0007; update `assistant/docs/architecture/client.md`
- [x] T443 [P] Update root/`assistant` README Client section
- [x] T444 MCP stdio regression smoke (SC-006)
- [x] T445 Run full `quickstart.md` pass narrative
- [x] T446 Update `assistant/specs/SPECS.md` — 010 ship/active handoff
- [x] T447 [P] CHANGELOG Unreleased Client notes
- [x] T448 Constitution check: no framework/presentation writes
- [x] T449 Mark AWP parent rollup when 10.0–10.41 closed

---

## Dependencies & order

1. Phase 1 Setup → Phase 2 Foundation (**10.0**, includes US41 tokens)  
2. Then follow **spec implementation order** (US1 → US2 → US3 → US8 → US12 → US4 → … → US40 → US41 polish)  
3. Prefer **009 shipped** before US4/US6/US10 artefact honesty (already shipped)  
4. US40 may pair early with US24 first-run after shell exists  
5. US39 a11y can harden continuously but gates at **10.39**

### MVP demo slice

Foundation **10.0** → US1 → US2 → US3 → US8 → US40 (lanes) → stop and validate before deeper panes.

---

## Notes

- One AWP card at a time; tick Speckit T-ids when card closes  
- Do not invent framework content; LLM must not override grounding  
- Design tokens from **10.0**; no Inter/Roboto/Arial brand face; border-first white UI  

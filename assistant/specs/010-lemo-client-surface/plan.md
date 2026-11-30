# Implementation Plan: Lemo Client Surface

**Branch**: `010-lemo-client-surface` | **Date**: 2026-11-28 | **Spec**: [spec.md](./spec.md)

**Canonical design:** [`../../../base.md`](../../../base.md) (`assistant/base.md`)  
**Program:** [`../001-lemo-full-product/`](../001-lemo-full-product/) · **OQ:** [`../OPEN-QUESTIONS.md`](../OPEN-QUESTIONS.md) · **Chronology:** [`../SPECS.md`](../SPECS.md)  
**UX:** [`../../docs/product-ux.md`](../../docs/product-ux.md)  
**Execution:** Speckit defines; AWP ships — **one user story at a time** (US1 → US41).  
**Depends on:** MCP + capabilities through `008` (**shipped**); **prefer `009` shipped before US4/US6 polish**  
**Clarify:** session 2026-11-28 defaults in spec (MCP coexistence; `assistant/` paths; GapAnalysis-first; no SaaS; design system)

## Summary

Ship a **production** Lemo-native **assessment & orientation workspace** under `assistant/client/` as **one feature (`010`)** — **US1–US41**. **Ship path:** `client/public/` multi-pane SPA served by `lemo-client` (Vite+React remains optional/future). Includes **Settings → Model / subscriptions** (Cursor · API · local · paste) and a **minimal white, border-first design system** (US41 / `contracts/design-system.md`). Chat is the shell; panes + depth + ops are mandatory. Backend: localhost HTTP + conversation/working_context/feedback/ops + `LlmPort`. MCP remains. **No chat-only cut; no `011` split.**

## Technical Context

**Language/Version**: Python 3.11+ (`lemo` package) + TypeScript (client SPA)  
**Primary Dependencies**: Existing application services (explain, search, catalogue, skills, capabilities, deliverables, health, diagnostics, repo_evidence); new FastAPI (or Starlette) localhost adapter; Vite + React + TS; optional cloud LLM SDK behind `LlmPort`; Mermaid client-side  
**Storage**: Extend `assistant/data/lemo-app.sqlite` for sessions/messages/artefact links; outputs remain under `assistant/outputs/`  
**Testing**: pytest for HTTP contract + conversation/scope/abstain invariants; client component/e2e smoke (Playwright or Vitest + manual brand checklist); MCP stdio regression smoke (SC-006)  
**Target Platform**: Local desktop operator (macOS/Linux/Windows); browser against `127.0.0.1`  
**Project Type**: Hexagonal modular monolith + first-class SPA under `assistant/client/`  
**Performance Goals**: First meaningful paint of shell &lt; 2s local; turn progress via SSE; GapAnalysis artefact open without full page reload  
**Constraints**: assistant-scoped paths; framework/presentation RO; bind localhost only; no public hosting; no invent/general-knowledge mode; no MCP removal  
**Scale/Scope**: Single operator; **41 user stories** (US1–US41); design system + Model/subscriptions; GapAnalysis E2E; one specs  
**Deferred**: Root `client/` package; Cursor cookie SSO; provider OAuth (optional later); SaaS; mobile apps; bundled local model weights; Nuxt; formal WCAG cert programme; inventing disabled deliverables; `011` split; dark-mode-first theme

## Constitution Check

| Gate | Pre-design | Post-design |
|------|------------|-------------|
| Assistant-scoped paths | PASS | PASS — `assistant/client/` + `adapters/http_local/` + specs under `assistant/` |
| Framework/presentation isolation | PASS | PASS — client/API never write `framework/` or `presentation/`; repo_path RO |
| Framework authority / abstain | PASS | PASS — conversation service forbids LLM override of abstain/partial/covered |
| Hexagonal modular monolith | PASS | PASS — HTTP is inbound adapter; domain stays MCP/HTTP-free; MCP adapter unchanged |
| Speckit define / AWP ship | PASS | PASS — plan/tasks define; ship US-by-US via AWP (`10.x`) |
| Production quality (no POC track) | PASS | PASS — tests, docs, ADR-0007, install coexistence |

## Project Structure

### Documentation (this feature)

```text
specs/010-lemo-client-surface/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/lemo-client-surface.md
├── contracts/design-system.md
├── checklists/requirements.md
├── spec.md
└── tasks.md                 # via /speckit-tasks (not this command)
```

### Source / deliverables (at ship, incremental by US)

```text
assistant/
  client/                          # Vite + React + TS SPA
    design-system.md | src/styles/tokens.css
    src/
      shell/ memory/ scope/ map/ grounding/ split/ unknowns/
      presentation/ artefacts/ journeys/ contexts/ spine/
      passage/ glossary/ templates/ evidence/ compare/ export_pdf/
      setup/ drafts/ audit/ palette/ skills/ feedback/
      catalogue/ assessment/ sessions/ outputs/ trust/
      ui/                          # shared buttons, inputs, badges, panes…
  src/lemo/
    application/conversation/
    application/working_context/
    application/feedback/
    adapters/http_local/
    adapters/mcp_stdio/            # UNCHANGED
    adapters/sqlite/app_db.py      # sessions, contexts, unknowns, drafts, audit, feedback, attachments
    ports/                         # LlmPort optional
  docs/ … adr/ADR-0007-lemo-client-surface.md
  tests/ conversation/ http_local/ working_context/ evaluation/
```

**Structure Decision**: One Speckit feature `010` for the entire client surface (US1–US29). Dual code surface under `assistant/` only. No `011` split for the same product.

## Complexity Tracking

| Concern | Why Needed | Simpler Alternative Rejected Because |
|---------|------------|--------------------------------------|
| Optional `LlmPort` | Claude-like conversational shell | Structured-only fails shell bar |
| SPA + HTTP | Browser cannot use MCP stdio | MCP-only traps non-IDE users |
| Full pane set + US18–US29 depth | Professional Lemo workspace | Chat-only / deferred `011` rejected — one specs |

No unjustified hex violations: HTTP and MCP are peer inbound adapters.

## Approach (post-clarify) — ship one US at a time

1. Foundation + **US41 tokens/components** + US1–US3 + US8 + US12 (shell, honesty, memory, presentation).
2. US4 + US10 + US11 + US9 (artefact, split, unknowns, map) — prefer after `009`.
3. US5–US7 + US13–US17 (catalogue, assessment, journeys, contexts, dual out, spine, sessions, composition).
4. US24–US25 (first-run + autosave) early enough to protect operators.
5. US18–US23 (viewer, glossary, templates, attachments, compare, PDF).
6. US26–US29 (egress audit, palette, skill invoke, feedback).
7. US30–US39 (phase journeys 2–7, import, backup, ops UI, multi-product, confidential, notify, find/pin, unlocked panes, a11y).
8. **US40** Model / subscriptions early (pair with US24 first-run).
9. **US41** design tokens with foundation — enforce on every later UI story.

## Speckit ↔ AWP map (preview)

| Speckit slice | Story | AWP (suggested) |
|---------------|-------|-----------------|
| T-found-* | Foundation | **10.0** |
| T-US1-* … T-US29-* | Core + professional depth | **10.1–10.29** |
| T-US30-* … T-US39-* | Upgrade residuals | **10.30–10.39** |
| T-US40-* | Model/subscriptions Cursor·API·local·paste | **10.40** |
| T-US41-* | Design system minimal white | **10.41** (start with **10.0**) |

Exact T-ids land in `tasks.md` via `/speckit-tasks`.

## Phase 0 / 1 outputs

- [research.md](./research.md)
- [data-model.md](./data-model.md)
- [contracts/lemo-client-surface.md](./contracts/lemo-client-surface.md)
- [contracts/design-system.md](./contracts/design-system.md)
- [quickstart.md](./quickstart.md)

## Next

[`tasks.md`](./tasks.md) via `/speckit-tasks` → AWP **10.0–10.41** → ship **one card at a time**. Prefer closing `009` before artefact/split/compare polish. **Do not create `011` for this surface.**

# Implementation Plan: Client workspace depth

**Branch**: `011-client-workspace-depth` | **Date**: 2026-11-28 | **Spec**: [spec.md](./spec.md)

**Canonical design:** [`../../../base.md`](../../../base.md)  
**Program:** [`../001-lemo-full-product/`](../001-lemo-full-product/) · **Chronology:** [`../SPECS.md`](../SPECS.md)  
**Prior:** [`../010-lemo-client-surface/`](../010-lemo-client-surface/) (engineering ship\*)  
**UX:** [`../../docs/product-ux.md`](../../docs/product-ux.md)  
**Execution:** Speckit defines; AWP ships — **one user story at a time** (US1 → US6).  
**Depends on:** `010` Client HTTP + `client/public/` ship path + conversation/scope/unknowns sanitize

## Summary

Deepen the shipped **010** Client so VERIFICATION asterisks close: **artefact-primary mid-workspace**, **real Phase 1–7 journeys** on the shared engine with soft-confirm, **skill micro-flows**, **in-panel Unknowns resolve**, **keyboard path + intentional motion**, and **packaged human brand/usability kits**. No new framework brain, no MCP removal, no chat-only cut, no inventing disabled deliverables.

## Technical Context

**Language/Version**: Python 3.11+ (`lemo`) + vanilla JS/CSS in `assistant/client/public/` (canonical ship path)  
**Primary Dependencies**: Existing `http_local`, `ConversationService` (journeys, scope `propose`, unknowns), skills/catalogue/capabilities/deliverables; no new transport  
**Storage**: Extend `client_journeys` / unknowns / optional journey step metadata in `lemo-app.sqlite`; no `framework/` writes  
**Testing**: pytest http_local + conversation; expand smoke; optional keyboard checklist doc; human kits as docs  
**Target Platform**: Local desktop browser → `127.0.0.1:8787`  
**Project Type**: Hexagonal modular monolith + static Client SPA under `assistant/client/public/`  
**Performance Goals**: Workspace reveal &lt; 300ms perceived; journey advance round-trip local; no full reload on step change  
**Constraints**: assistant-scoped; framework RO; abstain/coverage immutable; scope mega-cap + map `propose` retained; localhost bind  
**Scale/Scope**: Six user stories; deepen existing panes — not a greenfield Client  

## Constitution Check

| Gate | Pre-design | Post-design |
|------|------------|-------------|
| Assistant-scoped paths | PASS | PASS — only `assistant/client/public/`, `adapters/http_local/`, `application/conversation/`, docs/specs |
| Framework/presentation isolation | PASS | PASS — journeys/skills never write `framework/` |
| Framework authority / abstain | PASS | PASS — skill micro-flow and journey generate reuse explain/deliverables; no LLM abstain override |
| Hexagonal modular monolith | PASS | PASS — HTTP adapter + application services; MCP unchanged |
| Speckit define / AWP ship | PASS | PASS — plan/tasks define; AWP `11.x` ships US-by-US |
| Production quality | PASS | PASS — tests + kits + smoke; no POC track |

## Project Structure

### Documentation (this feature)

```text
specs/011-client-workspace-depth/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/client-workspace-depth.md
├── checklists/requirements.md
├── spec.md
└── tasks.md                 # via /speckit-tasks (not this command)
```

### Source / deliverables (incremental by US)

```text
assistant/
  client/public/
    index.html                 # secondary chrome demotion; journey/unknowns panels
    tokens.css                 # workspace density + motion tokens
    js/main.js                 # journey step chrome, skill micro-flow UX, unknowns in-panel, keyboard
  src/lemo/
    application/conversation/
      service.py               # journey step gates, skill micro-flow orchestration hooks
      journey_steps.py         # NEW (optional extract): step defs per phase
      unknowns_sanitize.py     # retained
      scope.py                 # retained caps / propose
    adapters/http_local/routes.py
      # journey advance with gate errors; skill invoke micro-flow payload;
      # unknowns resolve body (already exists — wire UI)
  docs/
    brand-sc007-review.md      # extend → human kit
    usability-sc003-sc009-kit.md  # NEW
    a11y-client.md             # keyboard path + motion
  tests/
    conversation/              # journey gates, skill micro-flow
    http_local/                # contracts
```

**Structure Decision**: Extend **010** ship path (`client/public/` + `http_local` + conversation). Do **not** revive Vite/React as the ship target in 011.

## Complexity Tracking

> No constitution violations requiring justification.

## Speckit ↔ AWP map (preview)

| Speckit | AWP (indicative) | Stories |
|---------|------------------|---------|
| Plan/tasks define | `11.0` foundation | Layout tokens, journey step schema |
| US1 | `11.1` | Artefact-primary mid-workspace |
| US2 | `11.2` | Guided journeys + soft-confirm gates |
| US3 | `11.3` | Skill micro-flow |
| US4 | `11.4` | Unknowns in-panel resolve |
| US5 | `11.5` | Keyboard + motion |
| US6 | `11.6` | Human review kits + SPECS/VERIFICATION links |

Exact T-ids land in `tasks.md` via `/speckit-tasks`.

## Phase outputs

| Phase | Artifact | Status |
|-------|----------|--------|
| 0 | [research.md](./research.md) | Generated |
| 1 | [data-model.md](./data-model.md), [contracts/](./contracts/), [quickstart.md](./quickstart.md) | Generated |
| 2 | [tasks.md](./tasks.md) | Generated 2026-11-28 — AWP `11.0`–`11.6` |

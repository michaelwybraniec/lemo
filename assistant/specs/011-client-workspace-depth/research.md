# Research: Client workspace depth (011)

**Date**: 2026-11-28 · **Spec**: [spec.md](./spec.md)

All Technical Context items resolved against 010 VERIFICATION + shipped Client code. No open NEEDS CLARIFICATION.

---

## Decision: Deepen `client/public/`, do not switch ship path to Vite/React

**Rationale**: 010 already shipped and smoke-tested the vanilla public shell; Vite SPA is orphaned. Rewriting chrome for density/journeys would burn schedule without user value.

**Alternatives considered**: React rewrite for 011 — rejected (scope creep, dual clients). Parallel Nuxt — rejected (constitution / prior decide).

---

## Decision: Journey = gated step machine on shared ConversationService

**Rationale**: Spec forbids a second brain. `JOURNEY_STEPS` already exist (`situation → scope → evidence → orient → generate → review`). 011 adds **entry/exit criteria** (especially scope soft-confirm) and phase-labelled copy for Phases 2–7, plus UI step chrome.

**Alternatives considered**: Separate journey microservice — rejected. Wizard that auto-accepts scope — rejected (FR-032 / soft-confirm).

---

## Decision: Map/journey scope expansion stays on `propose` + caps

**Rationale**: 010 closed FR-032 with `action=propose` and ≤3 dims / ≤2 phases. Journey Advance must call the same rules; never silent `broaden`/`accept`.

**Alternatives considered**: Auto-accept on Advance — rejected.

---

## Decision: Skill micro-flow = orchestrated Client actions, not metadata success

**Rationale**: Curated skills already carry purpose/refs. Micro-flow steps: (1) inject situation hint from skill, (2) `propose` scope from refs when dims/phases present, (3) open catalogue/passage, and/or (4) hand off to generate when enabled — each using existing endpoints. Ungrounded → refuse.

**Alternatives considered**: LLM-only skill runner — rejected (authority). Metadata dump as done — rejected (010 Partial).

---

## Decision: Unknowns resolve in-panel (forms), keep sanitize

**Rationale**: API already supports resolve actions; UI used `window.prompt`. Replace with inline note + Resolve / Dismiss. Keep `unknowns_sanitize` filtering.

**Alternatives considered**: Modal dialog component library — unnecessary; native form fields suffice.

---

## Decision: Mid-workspace density via progressive disclosure CSS/DOM

**Rationale**: Demote right-column peers into `<details>` / tabs / “More framework tools” so centre artefact + left conversation dominate after `lemo-workspace-open`. First-paint rules from 010 unchanged.

**Alternatives considered**: Remove map/catalogue entirely — rejected (spec requires specialised panes). Floating panels — rejected (noise).

---

## Decision: Human kits document SC-007/003/009; do not auto-pass

**Rationale**: Spec US6 — engineering ships scripts/score sheets; SPECS stays honest until humans run them.

**Alternatives considered**: Agent-only brand Pass as Met — rejected (010 lesson).

---

## Decision: Motion = CSS transitions on workspace reveal + scope card + artefact open

**Rationale**: Spec needs ≥2 intentional motions; `prefers-reduced-motion` already partially handled in tokens — extend.

**Alternatives considered**: Heavy animation library — rejected.

# Quickstart validation: Client workspace depth (011)

**Purpose**: Prove each 011 user story against a running `lemo-client`.  
**Contracts**: [contracts/client-workspace-depth.md](./contracts/client-workspace-depth.md) · **Data**: [data-model.md](./data-model.md)  
**Baseline**: 010 SMOKE still green first.

## Prerequisites

```bash
cd assistant && source .venv/bin/activate
lemo-client   # http://127.0.0.1:8787/ — hard-refresh
```

## US1 — Artefact-primary mid-workspace

1. Cold load → first paint = brand + Situation only.  
2. Click **Open workspace**.  
3. **Expect**: Conversation + centre artefact dominate; right-column peers (`lemo-workspace-secondary`: map, unknowns, spine, catalogue, journeys, templates, generate) are **collapsed `<details>`** — not equal full columns of widgets.

## US2 — Phase 1 journey + soft-confirm

1. Open Journeys secondary → **Start Phase 1**. Note step title + entry hint.  
2. Enter a short situation mentioning Dim 8 / Phase 1 → Send.  
3. Advance until **Scope** → leave proposed → click **Advance**.  
4. **Expect**: HTTP/UI blocked (`scope_unconfirmed`); Accept scope → Advance proceeds.  
5. Continue to generate → gap artefact or honest refuse; Generate disclosure opens.  
6. **Exit** mid-journey → session id remains; reload session → state preserved.  
7. Start **Phase 4** → step chrome + phase-specific entry hint (not a no-op).

## US3 — Skill micro-flow

1. Catalogue & skills → Discover → invoke a curated grounded skill.  
2. **Expect**: `steps_done` + `next_hint` in spine/status; scope soft-confirm if proposed — not metadata-only.  
3. Invoke bogus id → refuse message (`outcome=refused`).

## US4 — Unknowns in-panel

1. Produce a partial answer with a real gap (or fixture).  
2. Open Unknowns → type inline note → **Resolve** (or **Dismiss**) — **no** `window.prompt`.  
3. **Expect**: Leaves open list; kind badges; debris never listed; empty copy when none open.

## US5 — Keyboard + motion

1. Follow `docs/a11y-client.md` keyboard path: situation → Send → Accept scope → Generate/artefact.  
2. Toggle OS reduced-motion → workspace/scope/artefact motions off.  
3. Confirm ≥2 named motions documented in `docs/a11y-client.md`.

## US6 — Human kits

1. Open [`docs/brand-sc007-review.md`](../../docs/brand-sc007-review.md) + [`docs/usability-sc003-sc009-kit.md`](../../docs/usability-sc003-sc009-kit.md).  
2. Confirm SPECS/VERIFICATION still mark SC-007/003/009 **open** until humans run sheets.

## Regression

```bash
PYTHONPATH=src python -m pytest tests/http_local/ tests/conversation/ -q --cov-fail-under=0
PYTHONPATH=src python scripts/smoke_client_010.py
# MCP stdio smoke as in 010
```

**Expect**: 010 contracts still pass; new 011 fixtures green. MCP entrypoints (`lemo-mcp`) unchanged.

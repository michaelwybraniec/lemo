# Contract: Client workspace depth (011)

**Date**: 2026-11-28 · Extends [`../../010-lemo-client-surface/contracts/lemo-client-surface.md`](../../010-lemo-client-surface/contracts/lemo-client-surface.md)

Localhost HTTP + `client/public/` UI. No MCP tool schema changes required for MVP (skills already discoverable); Client invoke deepens behaviour.

## HTTP deltas

| Method | Path | Behaviour |
|--------|------|-----------|
| POST | `/journeys/{phase}/start` | Unchanged start; response MUST include `phase`, `step`, `step_title`, `entry_hint` |
| POST | `/sessions/{id}/journeys/advance` | Body `{exit?: bool, skip?: string}`. **409/400** with `code=scope_unconfirmed` if advancing past scope without confirm/skip. Response: `{step, status, step_title, entry_hint, blocked?: …}` |
| GET | `/journeys` | Include per-phase `steps_preview` (titles only) |
| POST | `/sessions/{id}/skills/{skill_id}/invoke` | Success: `{outcome: "step_completed", steps_done, next_hint}`. Refuse: `{outcome: "refused", refuse}` — **not** metadata-only success |
| POST | `/sessions/{id}/unknowns/{uid}` | Body `{action: user_provided\|dismiss, note?}`. Validate note rules. |
| POST | `/sessions/{id}/scope` | Retain `propose` \| `accept` \| `narrow` \| `broaden` + mega-cap (010) |

## UI contracts

| Surface | Rule |
|---------|------|
| First paint | Unchanged: brand + situation; secondary hidden |
| Mid-workspace | After open: conversation + artefact primary; map/catalogue/journeys/templates secondary (`<details>` / collapsed) |
| Journey chrome | Visible step name + Advance + Exit; Advance disabled/blocked with message when scope unconfirmed |
| Skill invoke | Show `steps_done` / `next_hint` or refuse message in spine/status |
| Unknowns | Inline note field + Resolve / Dismiss buttons; kind badge; no `window.prompt` |
| Motion | Workspace reveal, scope appear, and/or artefact open — respect `prefers-reduced-motion` |
| Keyboard | Documented: focus situation → Send → Accept scope → Generate / artefact |

## Non-goals

- New MCP tools  
- New deliverable types  
- Auto-pass human SC-007/003/009  
- Writing under `framework/`

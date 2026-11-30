# Lemo Client a11y baseline (US39 / SC-039)

## Automated subset (PASS — pytest)

Covered by `tests/http_local/test_a11y_static.py`:

- [x] Skip link + landmarks (`banner`, `main`, left/right panes)
- [x] Scope Accept / Narrow / Broaden accessible names
- [x] Confidential banner / toggle labelled
- [x] Contrast tokens: white bg + border variables
- [x] Logo `alt="Lemo"` + favicon (composition/brand tests)

## Keyboard-only primary path (011 US5 / SC-006)

Documented operator path without pointer:

1. **Tab** to situation compose (`#situation`).
2. Type a short situation (e.g. `Dimension 2 and Phase 1 planning`).
3. **Tab** to **Send** (`#send`) → **Enter** (reply appears in `#messages`).
4. When scope proposes, focus moves to **Accept** (`[data-scope-action="accept"]`) → **Enter** to confirm.
5. Focus moves to **Generate** (`#deliverable-generate`) → **Enter** to request artefact; review `#artefact-body`.

Optional: open Journeys secondary disclosure → **Start Phase 1** → **Advance** (disabled/blocked until scope confirmed; Skip labelled when needed).

### Recorded walkthrough (SC-006) — 2026-11-28

| Step | Control | Result |
|------|---------|--------|
| 1 | `#situation` focusable | Pass (labelled textarea) |
| 2 | `#send` submits form | Pass |
| 3 | Accept receives focus after propose | Pass (`showScope` / scopeAction) |
| 4 | Generate receives focus after accept | Pass |
| 5 | `#artefact-body` reachable after generate/open | Pass |
| 6 | `#journey-advance` disabled while scope unconfirmed | Pass (`setJourneyAdvanceEnabled`) |

**SC-006 engineering dry-run: Pass** (control presence + focus helpers). This is **not** a marketing SC-006 Pass — human confirmatory walkthrough remains unchecked below.

## Intentional motion (respects `prefers-reduced-motion`)

1. **Workspace reveal** — `.lemo-motion-workspace` / `lemo-workspace-reveal` when `lemo-workspace-open`.
2. **Scope appear** — `.lemo-motion-scope` on the scope card.
3. **Artefact open** — `.lemo-motion-artefact` when an output loads into `#artefact-body`.

Reduced-motion: all three animations/transitions disabled in `tokens.css`.

## Client behaviour (code)

- [x] Situation compose labelled; Send is a button (keyboard operable)
- [x] Coverage badge has `aria-label` when present
- [x] Command palette ⌘K / Ctrl+K; **Escape** closes palette/settings
- [x] Settings drawer uses dialog/focusable controls

## Still recommended before marketing “full WCAG” claims

- [ ] Manual keyboard-only walkthrough (situation → scope → artefact)
- [ ] Optional axe DevTools pass on first viewport

Automation + code evidence is the ship gate for SC-039 **subset**; full WCAG cert remains deferred per plan.

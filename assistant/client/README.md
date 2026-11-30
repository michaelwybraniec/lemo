# Lemo Client (010)

Localhost SPA served from `public/` by `lemo-client` (Starlette static mount).

## Run

From the `assistant/` tree with the client extra installed:

```bash
pip install 'lemo[client]'
lemo-client
```

Default URL: **http://127.0.0.1:8787/** (127.0.0.1 only).

## Smoke in browser

1. Open the URL — you should see **brand header**, **working memory strip**, **three columns** (chat/scope · centre artefact tabs · map/catalogue), and **trust strip** (not chat-only).
2. Send a situation in the left column — messages appear with **coverage badges** when the API returns them.
3. Centre tabs: **Artefact**, **Citations**, **Split**, **Outputs**, **Compare**, **Find** — unimplemented API routes show honest empty / “not available on this server yet” copy.
4. Right column: **12×7 orientation map**, **Unknowns**, **Capability spine**, **Catalogue/skills**, **Journeys**, **Templates**, **Generate**.
5. **Settings**: Model lanes (Cursor / API / local), paste config, egress audit, backup/ops — degrades until routes ship.
6. **⌘K / Ctrl+K** opens the command palette.

## Static assets

| Path | Role |
|------|------|
| `public/index.html` | Landmark layout (SC-016 composition) |
| `public/tokens.css` | Design tokens (border-first white) |
| `public/js/main.js` | Application entry (ES module) |
| `public/lemo.png`, `lemo-icon-256.png` | Brand |

Vite/React under `src/` is optional; **ship path** is `public/` until `client/dist` exists.

## API

Contract: `specs/010-lemo-client-surface/contracts/lemo-client-surface.md`.  
Today’s server implements health, disclosure, sessions, and messages; additional panes call contract paths and handle **404** gracefully.
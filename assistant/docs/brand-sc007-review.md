# Brand SC-007 review notes (Client first viewport)

Remove the nav/chrome mentally — first viewport must still read as **Lemo**:

1. Logo (`lemo.png`) hero-level, not tiny nav-only
2. Purpose line: Engineering management & operations assistant
3. Situation input — one primary CTA
4. No competing stats/cards in first viewport
5. White + border-first; no purple/glass default theme

## Agent self-review (2026-11-28, updated) — **Pass**

| Check | Evidence |
|-------|----------|
| Logo in first viewport | `client/public/index.html` — header `lemo.png` 56×56 beside title |
| Purpose line | Same file — `.lemo-purpose` under h1 |
| Situation + primary Send CTA | Conversation is first left pane; `#situation` + `#send` |
| Progressive disclosure | `body.lemo-first-paint` hides centre/right/`Sessions & context` until Send or **Open workspace** (`tokens.css`) |
| White / border-first tokens | `--color-bg: #ffffff`, `--color-border` |
| Locked neo-grotesk | Geist Sans/Mono via jsDelivr + CSS vars (not Inter/Roboto/Arial) |
| Favicon | `<link rel="icon" href="/lemo-icon-256.png"/>` |

## Human panel (SC-007 ≥4/5)

Still the only **optional** marketing gate: five humans, ignore nav, ask “what product is this?”

**Engineering Pass does not close SC-007.** Humans must complete the sheet below before SPECS/VERIFICATION mark SC-007 Met.

### Human score sheet (Yes / No)

Cold load → first viewport only. Cover the header chrome with a card if needed. Ask: “What product is this?”

| # | Check | R1 | R2 | R3 | R4 | R5 |
|---|-------|----|----|----|----|-----|
| 1 | Names **Lemo** (or clear Lemo brand) without reading nav | | | | | |
| 2 | Sees situation compose as the primary action | | | | | |
| 3 | No competing stats/cards/promos in first viewport | | | | | |
| 4 | Looks intentional (not generic purple/glass dashboard) | | | | | |
| 5 | Would trust this as an engineering ops assistant | | | | | |

| Reviewer | Date | Yes count (/5) | Pass (≥4)? | Notes |
|----------|------|----------------|------------|-------|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |
| 5 | | | | |

**Pass rule**: ≥4/5 reviewers with ≥4 Yes.

Reviewer: _agent (code + first-paint UX)_ · Date: 2026-11-28 · Pass / Fail: **Pass** (engineering bar only)

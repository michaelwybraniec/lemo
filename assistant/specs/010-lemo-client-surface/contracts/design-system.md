# Contract: Lemo Client design system (010 / US41)

**Direction:** Minimal, pure white, Apple-like clarity (2027) — **border-first**, little shadow, little transparency.  
**Implements:** FR-056 · SC-041 · FR-018 · US17 · US39 (focus/contrast)

## 1. Brand assets

| Asset | Path | Use |
|-------|------|-----|
| Logo | `assistant/assets/lemo.png` | First viewport, about, empty states |
| Icon / favicon | `assistant/assets/lemo-icon-256.png` | Favicon, PWA/app icon, MCP already uses this |

Do not invent a second mark. Swap logo in place per `assistant/assets/README.md`.

## 2. Color tokens (light default — required)

| Token | Value (lock) | Use |
|-------|----------------|-----|
| `color.bg` | `#FFFFFF` | App canvas |
| `color.bg.subtle` | `#F5F5F7` | Secondary pane / zebra / input fill optional |
| `color.bg.elevated` | `#FFFFFF` | Menus (bordered), same white |
| `color.text` | `#1D1D1F` | Primary text |
| `color.text.secondary` | `#6E6E73` | Meta, captions |
| `color.text.inverse` | `#FFFFFF` | On accent/danger solid fills |
| `color.border` | `#D2D2D7` | Default 1px borders |
| `color.border.strong` | `#1D1D1F` | Emphasis / focus sibling |
| `color.accent` | derived from Lemo mark (document hex in Client tokens file at ship) | Primary button, links, focus |
| `color.danger` | `#C41E3A` or documented equivalent | Destructive |
| `color.success` | restrained green | Optional success only |
| `color.coverage.covered` | accent-tinted or green-gray | Badge |
| `color.coverage.partial` | amber-gray | Badge |
| `color.coverage.abstain` | neutral border + secondary text | Badge |

**Forbidden defaults:** purple-to-indigo gradients; cream/terracotta brochure look; dark-mode-as-default; glow accents.

## 3. Typography

| Role | Family (lock) | Size / weight guidance |
|------|----------------|------------------------|
| UI sans | **Geist Sans** (or documented neo-grotesk equivalent) | 14–16px body; 13px secondary; 20–28px titles |
| Mono | **Geist Mono** (or equivalent) | 12–13px paths, citations, config, code |
| Line height | 1.4–1.5 body; tighter for labels | |
| Measure | artefact prose ~65–75ch where practical | |

**Forbidden as brand UI face:** Inter, Roboto, Arial, undifferentiated `system-ui`-only branding.

## 4. Spacing · radius · border · elevation

| Token | Lock |
|-------|------|
| Space scale | `4, 8, 12, 16, 24, 32, 48` px |
| `radius.sm` | `6px` |
| `radius.md` | `8px` |
| `radius.pill` | **Do not use** for primary buttons |
| Border | `1px solid color.border` |
| Elevation | `none` default; optional `0 0 0 1px border` or single hairline shadow for menus only |
| Blur / glass | **Off** for primary chrome |

## 5. Motion

| Token | Lock |
|-------|------|
| Duration | 120–200ms for focus/hover; ≤300ms pane |
| Easing | standard ease-out |
| Purpose | hierarchy/presence — not noise; respect `prefers-reduced-motion` |

Ship ≥2 intentional motions in shell (e.g. soft-confirm appear, artefact pane open) without parallax gimmicks.

## 6. Components (required catalogue)

Each component documents variants + states (default / hover / focus-visible / disabled / loading):

- Button: primary · secondary · ghost · danger
- Input · Textarea · Select · Checkbox · Switch
- Link · Tab · Badge (coverage + inferred)
- Banner (confidential · trust · error)
- Soft-confirm bar
- Command palette
- Pane frame (bordered region)
- List / table row
- Citation chip
- Artefact markdown + Mermaid host
- Empty · Loading · Error
- Focus ring: visible, accent or strong border, ≥2px outline offset as needed for a11y

**Cards:** not the default container. Prefer pane border + padding. If a bordered group is needed, it is a **pane**, not a shadowed card.

## 7. Layout chrome

- First viewport: white, logo + purpose + situation — one composition (FR-018).
- Workspace: borders between chat / memory / map / artefact — not floating translucent panels.
- Settings Model/subscriptions: same tokens; forms use bordered inputs on white.

## 8. Implementation artifact (at ship)

Under `assistant/client/` (exact path at tasks):

- `design-system.md` or `src/styles/tokens.css` (+ short README)
- Components import tokens only
- Visual checklist in quickstart (SC-041)

## 9. Anti-patterns (fail review)

- Multi-layer shadows, neon glow, glassmorphism nav
- Purple AI gradient theme
- Pill-shaped primary CTAs by default
- Inter/Roboto/Arial as the brand typeface
- Missing favicon / wrong logo path
- One-off hex colors outside the token file

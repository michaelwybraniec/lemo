---
name: sf-agentic-chat-ui
description: >-
  Designs and refines San Francisco–style AI chat and agentic product UIs
  (Cursor, Linear, Claude, ChatGPT-class). Use when improving Lemo Client UX/UI,
  chat/compose, artefact review panes, progressive disclosure, density, or when
  the user asks for agentic, AI chat, or SF product UI polish.
---

# SF Agentic Chat UI

Apply this when editing `assistant/client/public/` (or successor Vite UI). Prefer calm, high-signal surfaces over enterprise dashboards.

## North star

The operator should always answer: **What am I doing now?** and **Where is the result?** One primary surface owns attention; everything else is quiet chrome or progressive disclosure.

**Chat-first (default):** situation → **inline scope card** → **inline generate card** → **artefact drawer**. Lemo objects stay first-class (010); chat is the intent shell. Relocate capabilities — never delete them.

## Layout laws

1. **One composition, one job** — Header + one guide line + chat shell. No competing banners.
2. **Stage the work** — await → scope → generate → review. Hide tools that belong to other stages (`data-flow`).
3. **Drawer owns the artefact** — Review: `#pane-centre` opens Result; **hide chat** (`lemo-drawer-open`). Close returns to packed chat. Compact memory stays.
4. **Chat is a packed centered thread** — Soft-confirm and Generate live as **inline cards** under messages (`#scope-inline`). No flex void between bubble and card.
5. **One CTA on the happy path** — Accept (scope) or Generate (after accept) is singular. No dual Accept / dual Generate in guide + drawer + card.
6. **Always-available rail** — `#lemo-rail` opens existing `#sec-*` panels (map, unknowns, catalogue, repo, journey, session, packet). Do not rebuild those UIs.
7. **⌘K is the parity net** — Every relocated surface must have a command.

## Visual system (SF product)

- **Light, border-first** — White / `#f5f5f7` / hairline borders. No glass, no purple glow, no multi-shadow stacks.
- **Type** — Expressive sans already in tokens (Geist). Clear hierarchy: title → section → body → meta.
- **Density** — Comfortable, not cramped. Prefer section breathing room over packing every control visible.
- **Radius** — Soft (8–12px) for panes and thread cards; avoid pill primaries unless design-system requires.
- **Motion** — 2–3 intentional transitions (workspace open, artefact appear). No decorative animation.
- **Flag** — `body.lemo-chat-first` (+ `lemo-drawer-open` when drawer visible).

## Chat / agent patterns

| Pattern | Do | Don't |
|--------|----|--------|
| Soft-confirm | Inline card: chips + why + Accept/Narrow/Broaden; focus Accept | Buried left-rail Accept; dual Accept |
| Generate | Inline generate card after accept; `#deliverable-generate` retained for listeners | Only a side Generate button |
| Messages | Soft bubbles, role clear, short | Heavy bordered cards, walls of text |
| Status | Coverage on memory + drawer toolbar | Loud badges on every turn |
| Citations | Chips; open passage without requiring drawer | Raw path walls |
| Tools | Rail + drawer More; Optional closed by default | Always-open zoo of panels |
| Empty states | Point back to the chat card | Competing primary CTAs in drawer |

## Artefact / document patterns

1. **Title first** — Product-readable title. Collapse `id` / `type` / timestamps into meta or `<details>`.
2. **Sections as scannable blocks** — Gaps, Covered, Recommendations with clear headings.
3. **Gaps are the hero** — More weight than Framework context; Gaps/Recommendations open by default.
4. **Framework context is secondary** — Smaller or collapsed after generate.
5. **Refs are footnotes** — Basename chips under the claim.
6. **Diagrams last** — Mermaid below recommendations or collapsed.
7. **Drawer header diet** — Back, coverage, Result, Export, Close; Packet / Generate again / Print / Scope under **⋯**.
8. **Covered unbound** — One-line callout + Bind repo (not a dead empty section).
9. **Tabs** — Result · History · More visible; Citations/Split/Compare/Find via More links or ⌘K.
10. **Close sync** — Close lands on generate card + Open result; guide stays quiet while drawer is open.

## Composition pass (chat-first polish)

- Why on cards ≤ ~90 chars; strip “Inferred / soft confirm / multiple areas” jargon.
- Coverage never as a grey wall under chat bubbles — badge + memory only.
- No guide **Continue** while `#scope-inline` owns Accept/Generate.
- Scope/generate: centered ~36rem column; messages `flex: 0`; card directly under bubble.
- Review: rail + full-width drawer only (no skinny orphan chat); artefact max ~56rem.
- Generate card secondaries: **Edit scope** / **Open result** text links.
- Quiet rail (sentence case, no ALL-CAPS shout).
- First-paint one-line hint; quiet “Chat” title once messages exist.

## Progressive disclosure checklist

Before shipping a UI change, verify:

- [ ] Happy path: Send → Accept (inline) → Generate → drawer Gaps
- [ ] Only one primary CTA for the current stage (no Continue + Accept)
- [ ] Compact `#memory-strip` visible after start (incl. presentation level)
- [ ] Desktop: packed chat on scope/generate; result hides chat; Gaps scannable
- [ ] Rail / ⌘K can open every matrix row (map, unknowns, catalogue, skills, journey, templates, repo, packet, compare, find, split, citations, history, session, contexts, settings)
- [ ] No missing DOM ids after relocate (`#sec-*`, `#deliverable-generate`, soft-confirm controls)
- [ ] Confidential / draft / runtime banners stay in `.lemo-banners`
- [ ] Trust strip remains
- [ ] Soft-confirm controls have accessible names; Accept focused on propose
- [ ] Mobile / narrow: chat + drawer still usable

## Anti-patterns (reject)

- Deleting capabilities to “simplify”
- Dashboard-in-a-chat (stat strips fighting the artefact)
- Dual Accept / dual Generate on the happy path
- Rebuilding map/catalogue instead of opening existing panels
- Equal visual weight for Situation / Framework / Gaps / Meta
- Showing Compare / Find / Split / Packet before the user asks
- Green COVERED chips that look like the main content

## Lemo application map

| Surface | File(s) |
|---------|---------|
| Tokens / layout | `assistant/client/public/tokens.css` |
| Shell | `assistant/client/public/index.html` |
| Flow + render | `assistant/client/public/js/main.js`, `util.js` |
| Contract | `assistant/specs/010-lemo-client-surface/contracts/design-system.md` |
| Smoke / parity | `assistant/specs/010-lemo-client-surface/SMOKE.md` |

When changing UI: bump `?v=` on `tokens.css` / scripts in `index.html`. Preserve progressive `data-flow` stages. Prefer **move DOM** (keep ids) over recreate.

## Review-stage priority (this product)

For Gap analysis review specifically:

1. Open artefact drawer; hide chat; memory stays
2. Structure Gaps as the primary list; Recommendations next
3. Soften Covered (repo) empty state + bind-path cue on generate card when unbound
4. Collapse Framework context and document meta
5. Keep Generate again as secondary; Optional tools closed
6. Advanced tabs live in drawer; More hosts relocated tools
7. Close drawer → return to packed centered chat

## Related

- Hard visual rules for branded marketing pages remain in user frontend-design rules; this skill owns **in-product agentic chat / workspace** UX.
- For deeper citation / passage UX notes see [reference.md](reference.md).

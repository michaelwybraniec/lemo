# 010 browser smoke (chat-first + parity)

Do these in order with a normal web browser. Hard-refresh so `?v=` assets load.

**010 ship note:** Scope/generate = **centered packed chat** (bubble + card, no void). Result = **rail + full-width drawer** (chat hidden; Close returns to chat).

## Happy path (5 steps)

1. **Start the app.** From `assistant`, run `lemo-client`. Open **http://127.0.0.1:8787/?v=20261129cr** (hard-refresh). First paint: **Lemo brand + purpose + Situation** + one-line hint (not the full dashboard). Rail hidden until work starts.

2. **Send a situation.** Best prompt: “Engineering readiness for an AI-native product team. Phase 1 current-state assessment for Dimension 8…”. **Send**. No assistant echo bubble; no grey coverage wall. Scope card sits **directly under** the user bubble (≤~24px gap), centered.

3. **Accept scope (inline).** Scope card: short why + chips + Accept / Narrow / Broaden. Guide must **not** show Continue alongside Accept. Click **Accept scope**. Card becomes **Generate** with **Edit scope** text link — still packed under the bubble.

4. **Generate.** Click **Generate Gap analysis**. Chat hides; **guide strip hidden**; no Continue/← Scope ghosts. Tabs = Result · History · More (no duplicate “Result” title). Packet under ⋯. Artefact = **ready**. Presentation only on generate/review. Close → packed generate card + Open result.

5. **Settings + ⌘K.** **Settings** → Active lane + Notifications. **⌘K** → “health” / “map” / “Export”. Footer updates.

## Capability parity checklist (ship gate)

Every row must open once via **UI or ⌘K** in a single session. **Do not ship** if any row is unreachable.

| Capability | How to open | Pass |
|------------|-------------|------|
| Situation Send | Chat compose | ☐ |
| Inline scope Accept/Narrow/Broaden | `#scope-inline` | ☐ |
| Generate Gap analysis | Inline card → `#deliverable-generate` | ☐ |
| Artefact Result / Gaps | Drawer Result | ☐ |
| Export PDF | Drawer header Export | ☐ |
| Back / crumbs | Guide strip | ☐ |
| Compact memory + presentation | Memory strip | ☐ |
| Coverage | Memory + drawer badge | ☐ |
| Orientation map | Rail Map / ⌘K | ☐ |
| Unknowns | Rail Unknowns / ⌘K | ☐ |
| Catalogue + related | Rail Catalogue / ⌘K | ☐ |
| Discover skills | Catalogue / ⌘K | ☐ |
| Repo bind | Rail Repo / generate cue | ☐ |
| Agent packet copy | Drawer Packet / header | ☐ |
| Packet import | Drawer More | ☐ |
| History (outputs) | Drawer History / ⌘K | ☐ |
| Citations + passage | Drawer Citations / chat chips | ☐ |
| Split | Drawer Split / ⌘K | ☐ |
| Find + pins | Drawer Find / ⌘K | ☐ |
| Compare | Drawer Compare / ⌘K | ☐ |
| Phase journey start/advance/exit | Rail Journey / ⌘K | ☐ |
| Templates | Drawer More / ⌘K | ☐ |
| Capability spine | Drawer More | ☐ |
| Sessions / new | Rail Session / ⌘K | ☐ |
| Working contexts | Session panel / ⌘K | ☐ |
| Product binds | Repo panel More | ☐ |
| Attachments | Repo panel More | ☐ |
| Feedback | Repo panel More | ☐ |
| Settings / LLM lanes | Header Settings | ☐ |
| Notify toggle | Settings | ☐ |
| Confidential / draft / runtime banners | Top banners | ☐ |
| Trust health + disclosure | Footer | ☐ |
| Glossary hover | Select term in artefact | ☐ |
| Command palette | ⌘K | ☐ |

## Console check

After relocate: no errors for missing DOM ids (`#sec-map`, `#sec-unknowns`, `#sec-catalogue`, `#sec-repo`, `#sec-journeys`, `#sec-sessions`, `#sec-packet`, `#deliverable-generate`, `#presentation-level`, soft-confirm controls).

## Composition checks

| Check | Pass |
|-------|------|
| No Continue + Accept dual CTA | ☐ |
| No coverage wall in chat | ☐ |
| Desktop chat + Gaps co-visible | ☐ |
| Edit scope / Open result text links | ☐ |
| Covered unbound Bind repo | ☐ |
| Drawer ⋯ holds Generate again / Print / Scope | ☐ |

## Sign-off

- Happy path: ☐
- Parity matrix: ☐
- Composition: ☐
- Console clean: ☐
- Tester / date: ________

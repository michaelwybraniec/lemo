# Research: Lemo Client Surface (010)

**Date**: 2026-11-28 · **Spec**: [spec.md](./spec.md)

## R1 — Package location

**Decision**: Ship the UI under **`assistant/client/`**. Speckit/AWP/docs remain under `assistant/`. Do **not** create monorepo-root `client/` without a constitution amendment.

**Rationale**: Constitution I — all Lemo code under `assistant/`. Spec clarification already deferred the folder name to plan.

**Alternatives considered**:
- Monorepo-root `client/` → clearer product sibling, but violates constitution I
- Embed UI inside `assistant/src/lemo/` → mixes Python package with frontend toolchain
- Separate Git repo → premature; hurts single-install story

## R2 — Transport: localhost HTTP inbound adapter

**Decision**: Add a **localhost-only HTTP** inbound adapter (`adapters/http_local/`) that calls existing application use cases. Default bind **`127.0.0.1`** (no LAN/WAN listen). MCP stdio remains unchanged.

**Rationale**: Browsers cannot speak MCP stdio. Hex already treats MCP as one inbound adapter; HTTP is the natural second adapter for a product UI without coupling domain to React.

**Alternatives considered**:
- Client shells out to `lemo-mcp` / MCP SDK in Node → fragile process model; duplicates host concerns
- Electron + in-process Python → heavier desktop packaging for v1
- Public HTTP endpoint → violates local/no-public-hosting product stance

## R3 — Frontend stack

**Decision**: **Vite + React + TypeScript** SPA under `assistant/client/`. Calm chat shell + always-available side panes (scope, sources, catalogue, artefact). Brand assets from `assistant/assets/lemo.png`.

**Rationale**: Mature chat/artefact patterns; fast local DX; static build can be served by the local HTTP adapter in production mode. Spec demands Claude-like polish without dashboard clutter.

**Alternatives considered**:
- Nuxt/Vue → viable; no existing Nuxt in repo; defer unless team prefers
- SvelteKit → fine; smaller ecosystem for artefact/chat examples
- Pure server-rendered HTML → harder to get artefact panes + streaming UX to Claude-level polish

## R4 — Conversation orchestration (application layer)

**Decision**: New application module **`application/conversation/`** owns:
- Session lifecycle and soft-confirm scope state machine
- Turn handling that **always** obtains coverage/citations from `ExplainService` / retrieval / catalogue / skills / deliverables
- Presentation DTOs for the client (scope proposal, grounded answer chrome, artefact refs)
- Optional **outbound `LlmPort`** for prose phrasing only — **must not** override abstain/partial/covered or invent framework claims
- When lane is **Cursor host**, Client does not call `LlmPort` for prose; it builds **CursorHandoffPacket** instead

**Rationale**: FR-003 forbids a parallel ungrounded brain. Chat feel can still use a model; authority stays in grounding ports.

**Alternatives considered**:
- Pure structured UI with no LLM → meets honesty; fails “looks like Claude” conversational shell
- Client-side LLM calling tools with no server conversation service → duplicates policy; harder to eval
- Reuse Claude Desktop as required shell → contradicts FR-001

## R5 — Model / subscriptions UI (Cursor · API · local · paste — US40)

**Decision**: Dedicated **Settings → Model / subscriptions** with **three lanes**:

| Lane | What it means | How allowance/keys work |
|------|----------------|-------------------------|
| **A Cursor allowance** | Client = workspace UI; LLM spend in **Cursor** | MCP snippet + **Continue in Cursor** handoff/packet; **no** Cursor cookie scrape or fake billing API |
| **B Any API key** | Named cloud BYOK profiles | Presets + custom OpenAI-compatible; paste key |
| **C Local** | Ollama / LM Studio / localhost compatible | Base URL + model; key optional if server allows |

**Also required**:
- **Copy template** / **Paste config** / **Export config** (redacted default) — operator-provided config blocks
- Multiple named profiles; Active switch; Test connection
- Trust strip: lane + profile name (never secret)
- Starter templates: Anthropic, OpenAI, OpenRouter, Ollama
- No Active API/local + Cursor off → structured-only
- LLM must not override grounding; handoff packets preserve abstain

**Rationale**: People want Cursor allowance **and** any key **and** local **and** pasteable config in one Settings place. Honest Cursor support is host/handoff, not pretending Client can bill Cursor silently.

**Alternatives considered**:
- Only API keys → ignores Cursor subscribers
- Claim Client debits Cursor without Cursor → false; rejected
- Scrape Cursor/ChatGPT cookies → abusive/unavailable; rejected
- Single global key → fails multi-subscription operators
- Bundle local model weights → out of v1 size/scope

## R6 — Session storage

**Decision**: Persist sessions/messages/scope in **`assistant/data/lemo-app.sqlite`** (extend `AppDatabase`), not the framework index DB. LLM profiles/secrets in assistant-owned local config (file or sqlite — plan may pick; secrets never in git).

**Rationale**: 004 store split — app/ops vs framework index. Spec requires session history (FR-014).

## R7 — Streaming / progress

**Decision**: Use **SSE** (or chunked HTTP) for turn progress and deliverable generation status. Final structured objects are JSON events the UI mounts into panes.

## R8 — Security posture

**Decision**: Bind `127.0.0.1` only; no multi-user auth; CORS local only; repo_path allowlist; never write `framework/` / `presentation/` / product trees; respect sensitivity; never log raw API keys.

## R9 — Artefacts & Mermaid

**Decision**: Artefact pane loads GapAnalysis Markdown from outputs; Mermaid client-side; labelled raw fallback.

## R10 — Sequencing vs 009

**Decision**: Prefer shipping `009` fidelity before US4/US6/US10 polish.

## R11 — Process model / entrypoints

**Decision**: `lemo-client` starts HTTP + SPA; `lemo-mcp` untouched for MCP hosts including Cursor lane.

## R12 — ADR

**Decision**: **`ADR-0007-lemo-client-surface.md`**: localhost HTTP + `assistant/client/` + conversation authority + Model/subscriptions three lanes + MCP coexistence.

## R13–R27

(Prior research R13–R27 for workspace panes, journeys, backup, ops, a11y, etc. remain in force — see git history / earlier plan sections; US1–US39 unchanged in intent.)

## R28–R31

Upgrade residuals US30–US39 remain as previously decided (journeys 2–7, import, backup, ops UI, multi-product, confidential, notify, find/pin, unlocked panes, a11y).

## R32 — Design system (US41)

**Decision:** Minimal **pure white** Client UI with **border-first** structure:
- Canvas `#FFFFFF`; subtle `#F5F5F7`; text `#1D1D1F`
- 1px borders; **no** glass/blur primary chrome; **no** multi-layer shadows
- Radius 6–8px; no default pill primaries
- Type: **Geist Sans + Geist Mono** (or documented neo-grotesk + mono) — not Inter/Roboto/Arial
- Space: 4px scale; one restrained accent from Lemo mark
- Logo `lemo.png`; favicon `lemo-icon-256.png`
- Documented token + component contract: `contracts/design-system.md`
- Tokens land with foundation/shell so later stories do not invent styles

**Rationale:** User direction — Apple-like 2027 minimal white, but less shadow/transparency and more borders; full UI element coverage without generic AI purple SaaS look.

**Alternatives considered:**
- System font stack only → weak brand; forbidden as sole brand face
- Glassmorphism / heavy shadow Material → rejected
- Dark-mode-first → rejected as default
- Per-feature one-off CSS → rejected

## Locked defaults

| Topic | Lock |
|-------|------|
| Path | `assistant/client/` |
| API | localhost HTTP hex adapter |
| UI | Vite + React + TS |
| Visual | Minimal white · border-first · Geist(+mono) · logo/favicon from assets |
| Authority | Grounding/use cases win over LLM prose |
| LLM in Client | **Three lanes**: Cursor host/handoff · API profiles · local + **paste config** |
| Cursor allowance | Spent in Cursor via MCP + Continue in Cursor — not Client SSO scrape |
| Sessions + contexts + unknowns + drafts + audit + feedback | `lemo-app.sqlite` (+ assistant file blobs as needed) |
| Deliverable v1 | GapAnalysis artefact only |
| Workspace | US1–US41 in **one** feature `010` |
| SaaS/auth | Out of scope |
| MCP | Remains; not replaced |
| Follow-on feature | No `011` for same surface |

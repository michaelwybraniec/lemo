# Feature Specification: Lemo Client Surface

**Feature Branch**: `010-lemo-client-surface`  
**Created**: 2026-11-28  
**Status**: Draft — **plan complete** 2026-11-28; implement **one user story at a time** (P1 → P2) via AWP  
**Chronology**: Delivery Phase **9** (depends on shipped MCP + capabilities through `008`; recommended after `009` fidelity work for trustworthy deliverable panes)  
**Plan**: [`plan.md`](./plan.md) · [`research.md`](./research.md) · [`data-model.md`](./data-model.md) · [`contracts/lemo-client-surface.md`](./contracts/lemo-client-surface.md) · [`contracts/design-system.md`](./contracts/design-system.md) · [`quickstart.md`](./quickstart.md)  
**Program**: [`../001-lemo-full-product/spec.md`](../001-lemo-full-product/spec.md)  
**UX**: [`../../docs/product-ux.md`](../../docs/product-ux.md) (§1–§2)  
**Design source**: [`../../base.md`](../../base.md) §§1–2, §9 (representations), §10 (MCP as adapter only)

**Input**: Build a **production** Lemo-native **assessment & orientation workspace** as **one Speckit feature (`010`, US1–US41)** — not a thin chat MVP and not a follow-on `011`. Includes full workspace + depth + ops + Model/subscriptions lanes + a **documented minimal white design system** (Apple-like 2027 clarity: pure white, border-first, little shadow/transparency) covering typography, spacing, radii, components, logo, favicon, and all UI chrome.

## Clarifications

### Session 2026-11-28 (defaults)

- Q: Replace MCP hosts as the only primary path? → A: **No** — Lemo Client is a **first-class product surface** alongside MCP.
- Q: POC / spike track? → A: **No** — full-product quality (constitution VI). Spec → plan → tasks → AWP ship.
- Q: Generic chat that dumps tool JSON? → A: **Forbidden as the primary experience.** Conversation is the shell; Lemo presentation objects are first-class UI.
- Q: Where does client code live? → A: Under **`assistant/`** (constitution I); plan locks `assistant/client/`.
- Q: Multi-user auth / hosted SaaS? → A: **Out of this feature.** Local single-operator client.
- Q: Which deliverable types in artefact panes? → A: **Enabled capabilities only** — GapAnalysis E2E; refuse/disabled types show structured refuse UI, never fake renders. Next-step spine still shows what unlocks later.
- Q: Saved working contexts (base §2.4)? → A: **In scope for this feature** — durable local **Working Context** profiles (org/product/team/`repo_path` defaults) in addition to session history. Not deferred.

### Session 2026-11-28 (workspace completeness — no optimisation cut)

- Q: Cut map / split view / unknowns / journeys to keep MVP thin? → A: **No.** Ship the full professional workspace surface in this feature (US8–US17). Chat alone is insufficient for Lemo.
- Q: Chat vs panes primacy? → A: **Panes are the product; chat is the shell.** Canonical composition is mandatory (US17).
- Q: Invent ActionPlan/RACI in UI before matrix enables them? → A: **No documents invented.** Show honest next-step / refuse spine only.

### Session 2026-11-28 (professional depth — one feature, not 011)

- Q: Split remaining depth (passage viewer, templates, evidence files, compare, PDF, first-run, autosave, egress log, command palette, skill invoke, feedback) into a later feature? → A: **No. One specs — fold into `010` as US18–US29.** No parallel `011` for the same product surface.

### Session 2026-11-28 (upgrade — residual thin items into same specs)

- Q: Leave Phases 2–7, inbound packet import, backup, reindex/update UI, multi-repo, confidential banner, notifications, find/pin, unlocked deliverable panes, a11y baseline for later? → A: **No. Upgrade `010` with US30–US39.** Still one feature; still no invented disabled deliverables until matrix enables them.

### Session 2026-11-28 (LLM configuration — BYOK in client)

- Q: Configure LLM in the client? → A: **Yes.** Dedicated **Settings → Model / subscriptions** (also first-run). One place for **all** operator choices.
- Q: Use Cursor allowance **and** any API key **and** local? → A: **Yes — three first-class lanes** in that Settings UI:
  1. **Cursor allowance (hosted)** — Client does **not** scrape Cursor login or invent a Cursor billing API. Choosing this lane means: Lemo Client is the **workspace UI**; **conversational LLM spend happens in Cursor** via Lemo MCP + **Continue in Cursor** / session handoff / shared local session. Operator uses their Cursor subscription there. Client still runs structured tools locally.
  2. **Any API key (cloud BYOK)** — named profiles + presets (Anthropic, OpenAI, OpenRouter, Azure, Gemini API, Groq, …) or custom OpenAI-compatible.
  3. **Local** — Ollama / LM Studio / other OpenAI-compatible localhost base URL (key optional if server allows).
- Q: “Provided config to paste”? → A: **Yes.** Each preset offers a **copyable config template**; user can **Paste config** (TOML/JSON) to create/update a profile in one shot (including key if they paste it). Also **Export profile config** (secret redacted by default; optional include-secret with confirm).
- Q: Auto-auth Cursor IDE login into Client? → A: **No scrape / no fake SSO.** Cursor lane is explicit handoff/host mode, not cookie theft.
- Q: People have various subscriptions — support that? → A: **Yes** via multiple named profiles + Cursor lane + local lane; switch **Active** anytime.
- Q: Works with none selected? → A: **Yes.** Structured Lemo flows remain; prose degraded/templated — no inventing framework.

### Session 2026-11-28 (visual design system — minimal white)

- Q: Define styles, fonts, spacing, radii, shadows, typography, components, logo, favicon, buttons, all UI elements? → A: **Yes — in this feature (US41).** Ship a written **Lemo Client design system** (tokens + component rules) and implement the Client against it — not ad-hoc CSS.
- Q: Visual direction? → A: **Minimal, pure white, Apple-like clarity for 2027** — calm, lots of air, strong hierarchy — but **border-first**: prefer **1px borders** over shadows and glass. **Less shadow, less transparency/blur** than typical “glassmorphism” Apple marketing sites. No multi-layer soft UI; no dark-mode-first; no purple glow.
- Q: Fonts? → A: **Not** Inter / Roboto / Arial / raw system UI stack as the brand face. Use a distinctive neo-grotesk pair locked in the design system (default lock: **Geist Sans** + **Geist Mono** for paths/code/citations — or equivalent licensed neo-grotesk + mono if Geist unavailable). Load via project fonts, not “whatever the OS picks.”
- Q: Logo / favicon? → A: Canonical **`assistant/assets/lemo.png`**; favicon / app icon from **`lemo-icon-256.png`** (regenerate from logo per assets README). Brand appears hero-level on first viewport (existing FR-018).
- Q: Cards / pills / shadows? → A: **Default: no card chrome.** Panes separated by **hairline borders** and spacing. Corner radius **small (6–8px)** — not pill/`rounded-full` for primary controls. Shadows **none by default**; at most one hairline elevation token for rare floating menus — never stacked shadows.

## Product intent *(not implementation)*

Lemo Client must feel like a dedicated **engineering-management workspace**, not a generic chatbot with a logo.

| Leading chat UIs do well | Lemo Client must do better for Lemo |
| ------------------------ | ----------------------------------- |
| Calm message stream, readable prose | Same calm reading quality |
| Optional side artefacts | **Always-available** panes: scope, sources, catalogue, artefacts, map, unknowns |
| Tool results as text blobs | Structured **grounding** + **Framework \| Product \| Unknown** split |
| One undifferentiated reply | **First-class presentation-level control** (executive → working document) |
| Host brand dominates | **Lemo brand** is the product; host/model is disclosed |
| Session memory only in model context | Explicit **working memory** strip: scope, evidence, unknowns, framework version, last artefact |
| Free-form only | Optional **guided journeys** (e.g. Phase 1 — Understand current state) |
| Human-only or agent-only | **Dual output**: human artefact pane + agent packet copy |
| Flat topic list | **12 Dimensions × 7 Phases** orientation map |
| Citation chips only | **Passage viewer** opens real framework MD sections |
| Blank start only | **Templates gallery** from framework templates |
| Repo path only | **User-provided evidence** attachments (labelled) |
| One-shot reports | **Compare prior gap runs** in a Working Context |
| App-only reading | **PDF/print** stakeholder export |
| Sink-or-swim install | **First-run setup checklist** |
| Refresh loses work | **Draft autosave / crash recovery** |
| Disclosure text only | **Cloud egress audit log** (scrubbed) |
| Mouse-only chrome | **Command palette / keyboard path** |
| Skills as suggestions | **Skill invoke** as guided micro-flow |
| No learning loop | **Operator feedback** (thumbs + why) |
| Phase 1 only | **Guided journeys for Phases 1–7** |
| Outbound packet only | **Import agent packet / handoff in** |
| Scattered local state | **Full local backup / restore** |
| CLI-only ops | **Reindex / update from client UI** |
| Single product path | **Multi-product repo bindings** |
| Sensitivity buried | **Confidential banner** on sensitive artefacts |
| Watch the spinner | **Notify when generate completes** |
| Long artefacts hard to scan | **Find-in-artefact + pin concepts** |
| Forever GapAnalysis-only UI | **Unlocked deliverable panes when matrix enables** |
| Pointer-only assumptions | **Accessibility baseline** (keyboard, landmarks, contrast) |
| Host-locked model billing | **Settings → Model / subscriptions**: Cursor allowance lane **or** any API-key profile **or** local — plus **paste config** templates |
| Generic AI-purple chrome | **Minimal pure-white design system** — border-first, little shadow/transparency, locked type/spacing/components |

MCP remains the power-adapter for agents. This feature does **not** remove or weaken MCP.  
**Cursor allowance** = use Cursor + Lemo MCP. **Lemo Client chat prose** = configure your own LLM in the client (or run structured-only without a key).

### Canonical workspace composition *(required)*

```text
┌── brand + trust + confidential? + memory + palette + notify ─┐
│  situation · presentation · templates · setup · model/subs  │
│  multi-product binds · journeys (Phases 1–7) · import packet│
├──────── chat (shell) ──────┬── scope · map · unknowns · pins ─┤
│  conversation              │  citations → passage viewer     │
│  glossary · a11y landmarks │  skills discover + invoke       │
├────────────────────────────┴── artefact · find · compare · PDF┤
│  framework | product | unknown · attachments · unlocked types│
│  dual out · feedback · egress audit · reindex/update status  │
└──────────────────────────────────────────────────────────────┘
```

## Implementation order (one by one)

| Step | Story | Ship when |
|-----:|-------|-----------|
| 1 | US1 — Conversation shell + situation entry | Brand shell + situation reply path |
| 2 | US2 — Scope propose / confirm | Soft confirm before deep application |
| 3 | US3 — Grounded answers + citations + coverage | Covered / partial / abstain honest |
| 4 | US8 — Working memory strip | What Lemo knows is always visible |
| 5 | US12 — Presentation-level control | Executive…working doc as explicit control |
| 6 | US4 — Deliverable artefact pane (GapAnalysis) | Generate → preview → export |
| 7 | US10 — Framework \| Product \| Unknown split | Three-way honesty after assessment/explain |
| 8 | US11 — Unknowns / need-from-you panel | Explicit missing inputs |
| 9 | US9 — Framework orientation map (12×7) | Dimensions × Phases orientation |
| 10 | US5 — Catalogue & skills presentation | Browse/related + skills discover |
| 11 | US6 — Local product assessment path | `repo_path` + refuse bare URL |
| 12 | US13 — Guided journeys (Phase 1) | Guided path using same engine |
| 13 | US14 — Working Context profiles | Durable org/product/team context |
| 14 | US15 — Dual output (human + agent packet) | Copy structured packet for agents |
| 15 | US16 — Next-step / capability spine | Honest refuse + future unlock path |
| 16 | US7 — Sessions, outputs library, trust chrome | History, library, disclosure, docs |
| 17 | US17 — Canonical composition lock | Layout + brand composition acceptance |
| 18 | US24 — First-run setup checklist | Cold start readiness before first situation |
| 19 | US25 — Draft autosave / crash recovery | Situation + drafts survive refresh |
| 20 | US18 — Framework passage viewer | Citations open real framework sections |
| 21 | US19 — Glossary / term hover | Framework jargon explainable in place |
| 22 | US20 — Templates gallery | Start from framework templates |
| 23 | US21 — User-provided evidence attachments | Files/notes beyond repo_path (labelled) |
| 24 | US22 — Compare prior gap runs | Trajectory across artefacts in a context |
| 25 | US23 — PDF / print stakeholder export | Exec-readable export without the app |
| 26 | US26 — Cloud egress audit log | Scrubbed record of cloud model use |
| 27 | US27 — Command palette / keyboard path | Power-user workspace navigation |
| 28 | US28 — Skill invoke | Discovered skill runs as guided micro-flow |
| 29 | US29 — Operator feedback (thumbs + why) | Local feedback for eval improvement |
| 30 | US30 — Guided journeys Phases 2–7 | Full seven-phase journey catalogue |
| 31 | US31 — Import agent packet / handoff in | Inbound structured handoff into a session |
| 32 | US32 — Local backup / restore | Zip export/import of operator local state |
| 33 | US33 — Reindex / update from UI | Ops actions with 007-safe semantics |
| 34 | US34 — Multi-product repo bindings | Multiple local products per context/session |
| 35 | US35 — Confidential sensitivity banner | First-class chrome for sensitive artefacts |
| 36 | US36 — Generate-complete notification | OS/in-app notify when long generate finishes |
| 37 | US37 — Find-in-artefact + pin concepts | Search artefact + pin catalogue concepts |
| 38 | US38 — Matrix-unlocked deliverable panes | ActionPlan/RACI/etc. panes only when enabled |
| 39 | US39 — Accessibility baseline | Keyboard, landmarks, contrast, focus — ship bar |
| 40 | US40 — Model / subscriptions (Cursor · API · local · paste) | Three lanes + named profiles + pasteable config templates |
| 41 | US41 — Design system (minimal white) | Tokens + components + logo/favicon; border-first UI |

Do **not** start the next story until the prior story’s acceptance scenarios pass (recorded in `tasks.md` when generated). Ship **US41 foundation tokens** with **10.0 / shell** so later stories do not invent one-off styles.

## User Scenarios & Testing *(mandatory)*

### User Story 1 — Polished conversation shell and situation entry (Priority: P1)

An engineering manager or tech lead opens **Lemo Client** locally (without needing Claude Desktop or Cursor). The first viewport reads as **Lemo** — brand-forward, calm, single composition — with a clear place to describe a **situation, goal, or problem** in ordinary language (no role picker). They send a message and receive a readable response in a conversation layout comparable in clarity to leading assistant apps. Empty, loading, and error states are intentional and non-alarming.

**Why this priority**: Without a credible shell and situation entry, no specialised presentation can land; this is the product front door.

**Independent Test**: Install/run per docs → open client → brand visible without host chrome → submit a situation → receive a conversational response (or a clear connectivity/health failure with next step).

**Acceptance Scenarios**:

1. **Given** Lemo assistant runtime is healthy, **When** the user opens the client, **Then** the first screen presents Lemo branding, a short purpose line, and a situation input — not a generic “new chat” that could belong to any product after removing the logo.
2. **Given** a user who never selects a job title, **When** they describe a situation, **Then** the flow proceeds (role picker is not required).
3. **Given** the assistant runtime is unreachable, **When** the user opens the client or sends a message, **Then** they see a clear local-connection failure and how to recover — not a silent hang or invented answer.
4. **Given** a successful send, **When** the reply streams or completes, **Then** the message is readable (typography hierarchy, spacing) and does not dump raw protocol/tool payloads as the primary content.

---

### User Story 2 — Scope proposal and soft confirm (Priority: P1)

After the user describes a situation, Lemo proposes a **framework scope** (domains / practices / phases / dimensions as applicable), explains **why**, and asks for a **soft confirm**: accept, narrow, or broaden (at most one short clarifying exchange by default — no interrogation). Only after confirm (or an explicit “continue with proposed scope”) does the client treat the scope as agreed for deeper explain or application.

**Why this priority**: Matches product-ux §2 and base §2; prevents unscoped dump answers and builds trust before gap analysis.

**Independent Test**: Situation about a known framework area → UI shows proposed scope + rationale + accept/narrow/broaden → after accept, subsequent turns use that scope.

**Acceptance Scenarios**:

1. **Given** a situation that maps to framework material, **When** Lemo finishes interpretation, **Then** the client shows a distinct **scope proposal** object (not only buried in prose) with rationale.
2. **Given** a scope proposal, **When** the user chooses accept, **Then** the session records agreed scope and proceeds.
3. **Given** a scope proposal, **When** the user chooses narrow or broaden, **Then** Lemo revises the proposal and re-offers confirm without restarting the whole conversation.
4. **Given** a vague situation spanning many domains, **When** scope is proposed, **Then** the client shows a multi-domain union with labelled areas rather than collapsing into one invented narrative.

---

### User Story 3 — Grounded answers, citations, and coverage state (Priority: P1)

When the user asks for explanation or guidance, the client presents answers with an explicit **coverage state**: covered, partial, or abstain. Citations to framework sources are visible and inspectable. Partial answers name gaps. Abstentions state that the framework does not cover the ask and do **not** supply general-knowledge advice. Inferred relationships, when shown, are labelled inferred.

**Why this priority**: Grounding honesty is Lemo’s differentiator; a pretty chat that invents framework positions fails the product.

**Independent Test**: Covered question → sources shown; partial → gaps named; uncovered / “just give general advice” → abstain UI with no invented framework doctrine.

**Acceptance Scenarios**:

1. **Given** a question explicitly covered by the framework, **When** the user asks it in the client, **Then** the answer is marked **covered** and lists inspectable source references.
2. **Given** a partially covered question, **When** answered, **Then** the client marks **partial**, states what is and is not specified, and does not fill gaps with invented framework rules.
3. **Given** a not-covered question (including an explicit request for general advice), **When** asked, **Then** the client shows **abstain** and does not provide general-knowledge guidance as if it were framework-backed.
4. **Given** an inferred catalogue relationship, **When** shown, **Then** it is labelled **inferred** and not as an official framework statement unless validated.
5. **Given** official vs locally modified framework content, **When** cited, **Then** the client distinguishes those cases (does not attribute local mods to the official framework).

---

### User Story 4 — Deliverable artefact pane (GapAnalysis) (Priority: P1)

The user can request a **Gap Analysis** (enabled capability) from the conversation. The client presents generation progress, validation outcome, and a **first-class artefact view**: human-readable report (and diagram when present) beside or below the chat — not only a file path in a bubble. The user can open the saved export location known to Lemo, copy structured content for agents, and see provenance fields the product already exposes (scope, evidence labels, framework version when known). Disabled deliverable types show a structured refuse reason.

**Why this priority**: base §9 — people need human-friendly presentation of the same structured result agents consume; this is the specialised value vs generic chat.

**Independent Test**: Confirm scope → generate GapAnalysis → artefact pane shows readable report; JSON/export remains available; refused type shows refuse reason without a fake document.

**Acceptance Scenarios**:

1. **Given** GapAnalysis is enabled and scope is agreed, **When** the user requests a gap analysis, **Then** the client shows progress and then an artefact pane with the human-readable report.
2. **Given** a successful generate, **When** the artefact is shown, **Then** the user can access the durable export (path or open-in-folder equivalent) without leaving the product narrative.
3. **Given** a generate that fails validation or grounding policy, **When** the client reports it, **Then** errors are understandable and no misleading “success” artefact is presented as complete.
4. **Given** a deliverable type that is disabled/refused by the capability matrix, **When** the user requests it, **Then** the client shows the structured refuse reason and does not invent a document.
5. **Given** Mermaid or equivalent diagram content in the export, **When** the artefact is viewed, **Then** the diagram is rendered for humans (not only shown as raw code), unless rendering is impossible — in which case raw fallback is labelled as fallback.

---

### User Story 5 — Catalogue and skills as first-class presentation (Priority: P2)

Users can **browse** framework concepts and **related** concepts, and **discover skills** from a situation, through dedicated presentation — not only by reading tool output text. Inferred edges are labelled. Skills show purpose, applicability, and framework references. Selecting a concept or skill can seed or refine the conversation scope.

**Why this priority**: Knowledge navigation and skills are core program stories (`001` US2–US3); the client must present them as product affordances.

**Independent Test**: Open catalogue browse → open related with inferred label → from a situation, see ranked skills with framework refs → apply one to refine scope.

**Acceptance Scenarios**:

1. **Given** a rebuilt catalogue, **When** the user browses in the client, **Then** they can list/filter concepts and open one with provenance.
2. **Given** a concept with inferred relations, **When** related are shown, **Then** inferred items are labelled inferred.
3. **Given** a situation description, **When** the user asks for skills, **Then** the client shows ranked skills with framework references and does not fabricate skills.
4. **Given** a selected concept or skill, **When** the user applies it, **Then** conversation scope can be refined accordingly.

---

### User Story 6 — Local product assessment from the client (Priority: P2)

The user can attach or enter a **local product path** for repo-grounded gap analysis (same product rules as `008`/`009`: refuse bare remote URL without local path; read-only evidence; no writes into the product tree or `framework/`). The client surfaces evidence/fidelity labels so operators do not mistake framework context for product coverage.

**Why this priority**: Real EM use is “assess *our* checkout”; without this path the client is knowledge-only.

**Independent Test**: Provide absolute local `repo_path` → run gap analysis → artefact reflects local evidence rules; paste-only GitHub URL without path → clear refuse in UI.

**Acceptance Scenarios**:

1. **Given** a valid local product path the runtime may read, **When** the user runs gap analysis from the client, **Then** generation uses that path under existing Lemo assessment rules.
2. **Given** a bare remote repository URL without a local path, **When** the user tries to assess, **Then** the client refuses with the same product policy users see on MCP (no silent fetch theatre).
3. **Given** a completed local assessment, **When** the artefact is shown, **Then** repo-backed findings are distinguishable from framework context (fidelity posture from `009` when shipped; otherwise at least no claim that framework passages are product coverage).
4. **Given** a successful run, **When** the product tree is inspected, **Then** Lemo created no new files there and did not write `framework/` or `presentation/`.

---

### User Story 7 — Sessions, outputs library, and trust chrome (Priority: P2)

Users can return to **prior conversation sessions**, browse **past exports** known to Lemo’s outputs index, see **health/diagnostics** at a glance (framework reachable, index status), and read a clear **disclosure** that model inference may leave the machine even when framework files and outputs stay local. Docs state that MCP hosts remain valid parallel clients.

**Why this priority**: Makes the client a durable workspace; trust and coexistence prevent “MCP vs client” confusion.

**Independent Test**: Complete two sessions → reopen history; open outputs library entry; with runtime unhealthy, banner shows; disclosure visible in settings or about.

**Acceptance Scenarios**:

1. **Given** prior sessions exist, **When** the user opens history, **Then** they can resume or inspect a previous situation thread.
2. **Given** prior GapAnalysis exports in the outputs index, **When** the user opens the outputs library, **Then** they can open/preview an entry without regenerating.
3. **Given** unhealthy framework or index, **When** the user is in the client, **Then** a persistent trust/health indicator explains the limit (e.g. search degraded) rather than failing opaquely mid-answer.
4. **Given** any path that uses a cloud model, **When** the user views about/settings/disclosure, **Then** they are told prompts and retrieved passages may be sent to the model provider while MCP/server data can remain local.
5. **Given** published install docs for this feature, **When** read, **Then** they document Lemo Client **and** MCP host setup as supported entry points.

---

### User Story 8 — Working memory strip (what Lemo knows) (Priority: P1)

The client persistently shows **what Lemo currently knows for this work**: agreed scope (or “not confirmed”), coverage of last answer, evidence binding (`repo_path` or none), framework version / local-mod signal, enabled capability summary, last artefact id (if any), and presentation level. This strip updates as the session evolves and is visible without digging into chat history.

**Why this priority**: Without explicit working memory, the product regresses to prompt-amnesia chat; EMs cannot trust or audit the assistant’s state.

**Independent Test**: Accept scope + bind repo + run explain → strip shows all three; clear repo → strip shows evidence unbound; abstain turn → strip shows abstain.

**Acceptance Scenarios**:

1. **Given** an active session with accepted scope, **When** the user views the main workspace, **Then** agreed scope is visible without reopening chat messages.
2. **Given** a completed grounded answer, **When** the strip is inspected, **Then** last coverage state (covered/partial/abstain) is shown.
3. **Given** no `repo_path` bound, **When** the strip is inspected, **Then** evidence is explicitly “unbound / none” (not silently omitted).
4. **Given** framework health knows a version, **When** the strip is shown, **Then** framework version (and local-mod caution when diagnostics report mods) is visible.
5. **Given** a GapAnalysis artefact exists for the session, **When** the strip is shown, **Then** the last artefact is identifiable and openable.

---

### User Story 9 — Framework orientation map (12 Dimensions × 7 Phases) (Priority: P1)

Users see an **orientation map** of the Twelve Dimensions and Seven implementation Phases. Cells/areas light according to agreed scope and (when available) the latest gap/artefact findings. Selecting a Dimension or Phase can refine scope or seed a question. The map is orientation — not a fake “maturity green dashboard” inventing scores the framework did not compute.

**Why this priority**: Lemo’s framework is structurally 12×7; EMs navigate that grid. Catalogue lists alone do not orient.

**Independent Test**: Accept scope naming Dimension 8 + Phase 1 → those regions highlighted; click another Dimension → scope refine offered; no numeric maturity invented without framework criteria.

**Acceptance Scenarios**:

1. **Given** agreed scope includes named Dimensions/Phases, **When** the map is shown, **Then** those areas are visually emphasised.
2. **Given** a gap artefact with in-scope concepts, **When** the map is shown, **Then** related Dimensions/Phases can reflect artefact scope without inventing maturity scores.
3. **Given** the user selects a Dimension or Phase on the map, **When** they confirm, **Then** session scope can be refined or a situation prompt seeded.
4. **Given** no assessment scores exist, **When** the map is shown, **Then** it does not display fabricated percentage/RAG maturity as if measured.

---

### User Story 10 — Framework | Product | Unknown split view (Priority: P1)

For explain and assessment results, the client presents a **three-way split** (or equivalent clearly separated panels): **Framework says** (retrieved framework material), **Product shows** (repo-backed / user-bound evidence), **Unknown** (gaps, abstentions, missing inputs). Framework passages are never labelled as product coverage.

**Why this priority**: This is Lemo’s specialised honesty vs generic chat; matches `009` fidelity intent in the UI.

**Independent Test**: Local gap run with thin README → Product column cites README paths; Framework column shows context passages; Unknown lists missing evidence — no mixing.

**Acceptance Scenarios**:

1. **Given** a grounded explain with sources, **When** the split is shown, **Then** framework citations appear under Framework says.
2. **Given** a local assessment with repo evidence, **When** the split is shown, **Then** Product shows only repo-backed items with paths.
3. **Given** missing evidence for in-scope topics, **When** the split is shown, **Then** Unknown lists them explicitly.
4. **Given** framework context passages, **When** displayed, **Then** they are not marked as product “covered.”

---

### User Story 11 — Unknowns / need-from-you panel (Priority: P1)

The client maintains an explicit **Unknowns** list: information Lemo still needs from the user (team facts, owners, evidence, decisions) and questions the framework cannot answer (abstain topics). Users can answer an unknown (adds to session evidence/notes) or dismiss with reason. Unknowns are not only buried in prose.

**Why this priority**: Perfect Lemo is explicit about ignorance; hidden unknowns create false confidence.

**Independent Test**: Partial answer with gaps → Unknowns panel lists them; user supplies a note → unknown resolves or moves to “user-provided”; abstain topic appears as framework-cannot-answer.

**Acceptance Scenarios**:

1. **Given** a partial grounded answer with gaps, **When** the workspace updates, **Then** each material gap appears in Unknowns.
2. **Given** an abstain, **When** shown, **Then** Unknowns includes a framework-cannot-answer item with the abstain reason.
3. **Given** an unknown requesting user input, **When** the user provides an answer/note, **Then** the item is marked user-provided (not upgraded to official framework authority).
4. **Given** no unknowns, **When** the panel is shown, **Then** it states that explicitly (empty state), not hidden.

---

### User Story 12 — Presentation-level control (Priority: P1)

Users can explicitly set **presentation level**: executive overview · practice explanation · technical diagram · template/checklist · working document. The control is visible in the workspace (not only inferred). Changing level re-renders or re-asks the current topic at that depth without requiring a job title. Inference may suggest a default; user override wins.

**Why this priority**: base §2 / product-ux presentation levels are core; inference-only fails executives and ICs alike.

**Independent Test**: Same scope → switch Executive vs Working document → depth/format changes; no role picker required.

**Acceptance Scenarios**:

1. **Given** an active session, **When** the user opens presentation controls, **Then** all five levels are choosable.
2. **Given** a grounded answer at executive level, **When** the user switches to working document, **Then** the client produces or requests the deeper form for the same scope.
3. **Given** no job title selected, **When** levels are used, **Then** flows still work.
4. **Given** a user override, **When** a new turn runs, **Then** the override remains until changed (sticky on session).

---

### User Story 13 — Guided journey: Phase 1 Understand current state (Priority: P2)

Users may start a **guided journey** for Phase 1 (Understand current state) that walks: situation → scope confirm → evidence bind (optional repo_path) → explain/orient → GapAnalysis → review in split view + unknowns. The journey uses the same engine as free chat; it does not invent a second brain. Users can exit to free chat anytime without losing session state.

**Why this priority**: First-time EMs need a clear path; open chat alone under-serves the framework’s phased model.

**Independent Test**: Start Phase 1 journey → complete each step → end with artefact + split + unknowns; exit mid-journey → session retained.

**Acceptance Scenarios**:

1. **Given** the journey catalogue, **When** the user starts Phase 1, **Then** steps are listed and the first step is situation intake.
2. **Given** each step, **When** completed, **Then** the next step unlocks without skipping soft scope confirm.
3. **Given** the user exits the journey, **When** they continue in free chat, **Then** scope/evidence/artefacts already captured remain.
4. **Given** GapAnalysis is disabled (matrix), **When** the journey reaches generate, **Then** structured refuse appears — journey does not fabricate a report.

---

### User Story 14 — Working Context profiles (Priority: P2)

Users can create and select durable local **Working Context** profiles: name, product/org label, notes/constraints, default `repo_path`, default presentation level, optional default scope hints. New sessions can start from a context. Contexts do not write to external PM tools and do not invent framework content.

**Why this priority**: Repeat assessments need stable org/product memory; session-only history is not enough for professional use (base §2.4 now in scope).

**Independent Test**: Create context with repo_path → new session inherits bind defaults → edit context → subsequent sessions see update; delete context does not delete past exports.

**Acceptance Scenarios**:

1. **Given** no contexts, **When** the user creates one with required name, **Then** it persists locally across client restarts.
2. **Given** a context with default `repo_path`, **When** a new session starts from it, **Then** assessment binding uses that path (still subject to refuse rules if invalid).
3. **Given** a context selected, **When** the working memory strip is shown, **Then** active context name is visible.
4. **Given** a context is deleted, **When** prior sessions/exports are listed, **Then** historical artefacts remain in the outputs library.

---

### User Story 15 — Dual output: human artefact + agent packet (Priority: P2)

For deliverables (and optionally grounded answers), the client offers **Human view** (artefact pane) and **Agent packet** (copyable structured payload / prompt block suitable for another agent or MCP host) derived from the same underlying data — no meaning drift. Agent packet includes ids, paths, coverage/refuse, and framework refs as available.

**Why this priority**: Lemo is human-agentic; a perfect interface serves both without forcing Claude Desktop for export handoff.

**Independent Test**: Generate GapAnalysis → Human pane shows MD; Agent packet copies JSON or documented prompt block with same deliverable id and paths.

**Acceptance Scenarios**:

1. **Given** a successful artefact, **When** the user opens Agent packet, **Then** they can copy a structured representation that references the same deliverable id/export paths.
2. **Given** Human and Agent views, **When** compared, **Then** they do not contradict coverage, refuse, or paths.
3. **Given** an abstain grounded answer, **When** Agent packet is offered, **Then** it preserves abstain (does not invent an answer for the agent).

---

### User Story 16 — Next-step / capability spine (Priority: P2)

After a GapAnalysis (or from capabilities view), the client shows a **next-step spine**: what is enabled now, what is refused/disabled with matrix reasons, and what a natural follow-on would be when unlocked (e.g. action plan / RACI) — **without** generating those documents early. Users see an honest path, not a dead end after one report.

**Why this priority**: Professional workspace implies continuity; silent “only chat more” after gaps underuses the framework roadmap.

**Independent Test**: After gap artefact → spine lists GapAnalysis done; ActionPlan/RACI show refuse/disabled with reason; no fake plan file created.

**Acceptance Scenarios**:

1. **Given** capability_list, **When** the spine is shown, **Then** enabled vs disabled capabilities are distinguishable.
2. **Given** a disabled deliverable type, **When** the user selects it from the spine, **Then** structured refuse is shown and no document is invented.
3. **Given** a completed GapAnalysis, **When** the spine is shown, **Then** it indicates completion of that step and points to lawful next options only.

---

### User Story 17 — Canonical composition and brand lock (Priority: P2)

The shipped client implements the **canonical workspace composition** (brand + trust + working memory; situation + presentation level; chat shell; scope/map/unknowns; artefact + dual output; Framework|Product|Unknown). First viewport remains one branded composition (not a widget dashboard). Removing the logo still leaves a Lemo-specific layout (map/split/unknowns), not a generic chat clone.

**Why this priority**: Prevents ship of “chat + random panels”; composition is the product definition.

**Independent Test**: Brand review SC-007 + layout checklist against the canonical ASCII composition; no ship if chat-only.

**Acceptance Scenarios**:

1. **Given** a healthy session mid-work, **When** the main view is shown, **Then** chat, working memory, and at least one of map/unknowns/split/artefact are co-visible without navigating away.
2. **Given** the first viewport, **When** reviewed, **Then** it is one composition with brand + situation entry (not a multi-card dashboard).
3. **Given** brand chrome ignored, **When** reviewers assess layout, **Then** specialised Lemo panes remain recognisable as not generic chat.

---

### User Story 18 — Framework passage viewer (Priority: P1)

From any citation card, the user can **open the cited framework passage** in an in-app viewer (path, heading trail, body excerpt or section). Viewer is read-only against `framework/`. Local-mod caution is shown when diagnostics mark the source as locally modified. Closing the viewer returns to the same workspace state.

**Why this priority**: “Inspectable citations” without reading the source is theatre; EMs must verify grounding.

**Independent Test**: Covered answer with ≥1 citation → open viewer → see path/heading/content; no write under `framework/`.

**Acceptance Scenarios**:

1. **Given** a citation with a framework path, **When** the user opens it, **Then** a read-only passage viewer shows that material (or a clear unavailable state if missing).
2. **Given** local modifications for that path, **When** the viewer opens, **Then** local-mod caution is visible.
3. **Given** the viewer is open, **When** the user closes it, **Then** session scope, chat scroll, and panes are preserved.

---

### User Story 19 — Glossary / term hover (Priority: P2)

When framework jargon appears in answers or artefacts (Dimensions, Phases, named glossary terms), the user can reveal a **short glossary definition** sourced from framework glossary / catalogue — never invented. Missing terms show “not in glossary” rather than a fabricated definition.

**Why this priority**: Framework language is dense; leaving the app to decode terms breaks flow.

**Independent Test**: Answer mentioning a glossary term → hover/focus → definition from framework; unknown coinage → not-in-glossary.

**Acceptance Scenarios**:

1. **Given** a term present in the framework glossary/catalogue, **When** the user activates it in the client, **Then** they see a short grounded definition with source.
2. **Given** a term not in the glossary, **When** activated, **Then** the client states it is not defined — it does not invent a definition.

---

### User Story 20 — Templates gallery (Priority: P2)

Users can browse **framework templates** (from the framework templates catalogue / paths Lemo may read) and start a session or working document from a template. Starting from a template does not modify `framework/`; copies/working docs land under assistant-owned outputs or session drafts. Template use still respects grounding rules when applying framework content.

**Why this priority**: Blank chat under-serves checklist/working-document presentation levels; templates are first-class framework assets.

**Independent Test**: Open gallery → pick a template → session/draft created under assistant paths; `framework/` unchanged.

**Acceptance Scenarios**:

1. **Given** readable framework templates, **When** the user opens the gallery, **Then** they see a list with titles/paths.
2. **Given** a selected template, **When** the user starts from it, **Then** a draft/working copy is created outside `framework/`.
3. **Given** template start, **When** `framework/` is inspected, **Then** no writes occurred there.

---

### User Story 21 — User-provided evidence attachments (Priority: P1)

Beyond `repo_path`, users can attach **user-provided evidence** (notes, pasted transcripts, local files allowlisted for read) into the session. Attachments are labelled **user-provided**, appear under Product/Unknown flows as appropriate, and never as official framework citations. Binary/confidential handling follows existing sensitivity posture; oversized/disallowed types refuse clearly.

**Why this priority**: Real assessments mix repo signals with interviews and notes; repo_path alone is incomplete.

**Independent Test**: Attach a notes file → labelled user-provided in evidence/split; not listed as framework citation; disallowed type refuses.

**Acceptance Scenarios**:

1. **Given** an active session, **When** the user attaches an allowlisted local note/file, **Then** it appears as user-provided evidence.
2. **Given** attached evidence, **When** Framework|Product|Unknown is shown, **Then** attachments are not under Framework says as official doctrine.
3. **Given** a disallowed or unreadable file, **When** attach is attempted, **Then** the client refuses with a clear reason.
4. **Given** attachments stored for the session, **When** storage location is inspected, **Then** it is under assistant-owned data — not `framework/` or the assessed product tree unless the user explicitly chose a path already outside those trees per policy.

---

### User Story 22 — Compare prior gap runs (Priority: P2)

Within a Working Context (or session family), users can **compare two GapAnalysis artefacts** side by side: what changed in gaps/covered/unknowns at a structured level. Comparison does not invent trend scores; it presents diff of export fields/sections. If only one artefact exists, compare is disabled with explanation.

**Why this priority**: Professional use is longitudinal (“did we improve?”), not one-shot reports.

**Independent Test**: Two gap exports in one context → open compare → see structured differences; single artefact → compare unavailable.

**Acceptance Scenarios**:

1. **Given** two GapAnalysis artefacts linked to the same Working Context, **When** the user runs compare, **Then** a side-by-side or unified diff of structured sections is shown.
2. **Given** only one artefact, **When** compare is requested, **Then** the client explains that a second artefact is required — no fake baseline.
3. **Given** a compare view, **When** inspected, **Then** it does not display invented maturity percentages.

---

### User Story 23 — PDF / print stakeholder export (Priority: P2)

Users can export the current human artefact (GapAnalysis) or an executive presentation-level summary to a **PDF or print-ready** stakeholder form derived from the same structured data (no meaning drift). Export lands under assistant outputs (or OS print dialog) and does not require Claude Desktop.

**Why this priority**: base §9 lists PDF; executives often will not open the local app.

**Independent Test**: Successful gap artefact → export PDF/print → file or print preview contains same id/title/key sections as MD artefact.

**Acceptance Scenarios**:

1. **Given** a successful GapAnalysis artefact, **When** the user exports PDF/print, **Then** a stakeholder-readable document is produced from the same underlying data.
2. **Given** export success, **When** compared to the in-app artefact, **Then** coverage/refuse/ids do not contradict.
3. **Given** no artefact, **When** export is requested, **Then** the client refuses clearly.

---

### User Story 24 — First-run setup checklist (Priority: P1)

On first launch (or when unhealthy), the client shows a **setup checklist**: framework path reachable, index/health status, optional LLM key configured (or explicit skip), cloud disclosure acknowledged, open Lemo Client docs. User can proceed to situation entry only when minimum health gates pass (or with explicit degraded-mode acknowledgment when search is degraded).

**Why this priority**: Cold start without guidance fails SC-008 in practice; sink-or-swim is unprofessional.

**Independent Test**: Fresh config → checklist shows failing framework path → fix → checklist green → situation entry enabled.

**Acceptance Scenarios**:

1. **Given** first launch with missing framework, **When** the client opens, **Then** setup checklist blocks or clearly degrades with recovery steps.
2. **Given** healthy framework + index, **When** checklist is completed, **Then** the user can enter a situation.
3. **Given** no LLM key, **When** the user skips, **Then** structured flows remain available and disclosure still visible.
4. **Given** disclosure not acknowledged on first run, **When** cloud LLM would be used, **Then** the client requires acknowledgment first.

---

### User Story 25 — Draft autosave / crash recovery (Priority: P1)

Situation text, in-progress unknowns answers, and unsaved template drafts **autosave locally** so refresh, crash, or restart can restore them. User is prompted to restore or discard. Autosave never writes `framework/` or the assessed product tree.

**Why this priority**: Losing assessment narrative on refresh destroys professional trust.

**Independent Test**: Type situation → kill client → reopen → restore prompt → text recovered.

**Acceptance Scenarios**:

1. **Given** typed situation text, **When** the client restarts before send, **Then** restore is offered with the draft content.
2. **Given** restore declined, **When** a new blank session starts, **Then** the draft is discarded per user choice.
3. **Given** autosave occurs, **When** paths are inspected, **Then** drafts live under assistant-owned storage only.

---

### User Story 26 — Cloud egress audit log (Priority: P2)

When a cloud model is used, the client records a **scrubbed egress audit** entry: timestamp, session id, purpose (e.g. prose phrasing), bytes/token estimate if known, destination provider label — **not** full prompt/passage bodies by default. Users can view the log in settings. Local-only structured turns create no cloud egress entries.

**Why this priority**: Disclosure text alone is weak trust; operators need an auditable trail.

**Independent Test**: Turn with LLM → log entry appears scrubbed; turn without LLM → no cloud entry; settings show the log.

**Acceptance Scenarios**:

1. **Given** a turn that calls the cloud LLM, **When** audit is viewed, **Then** a scrubbed entry exists with time and purpose.
2. **Given** default settings, **When** an entry is inspected, **Then** full prompt/passage bodies are not stored in the audit log.
3. **Given** a structured local-only turn, **When** audit is viewed, **Then** no cloud egress entry is added for that turn.

---

### User Story 27 — Command palette / keyboard path (Priority: P2)

Users can open a **command palette** (keyboard shortcut) to jump to: new situation, scope confirm, map, unknowns, catalogue, skills, generate gap, outputs, contexts, settings, passage viewer for last citation, compare, export PDF. Actions respect current enable/refuse state.

**Why this priority**: Professional workspaces are keyboard-operable; mouse-only chrome is incomplete.

**Independent Test**: Shortcut opens palette → “gap” filters → run generate if enabled; disabled action shows refuse.

**Acceptance Scenarios**:

1. **Given** the workspace is focused, **When** the user opens the command palette via keyboard, **Then** commands are listed/filterable.
2. **Given** a disabled capability, **When** selected from the palette, **Then** structured refuse appears — no fake run.
3. **Given** primary actions, **When** reviewed, **Then** they are reachable via palette without pointer-only dead-ends for those actions.

---

### User Story 28 — Skill invoke as guided micro-flow (Priority: P2)

From skills discover, the user can **invoke** a curated skill: the client starts a short guided micro-flow (steps from the skill definition) that uses existing Lemo tools/use cases — it does not invent unsupported engineering requirements. Invoke is refused if the skill lacks framework refs or required tools are unavailable.

**Why this priority**: Discover without invoke leaves skills as brochureware.

**Independent Test**: Discover a skill with framework refs → invoke → complete ≥1 step with grounded tool use; skill without refs → refuse.

**Acceptance Scenarios**:

1. **Given** a skill with framework references, **When** the user invokes it, **Then** a guided micro-flow starts in the session.
2. **Given** an invoked skill step that needs explain/search, **When** it runs, **Then** grounding rules still apply (abstain possible).
3. **Given** a skill missing required grounding/refs, **When** invoke is requested, **Then** the client refuses rather than fabricating steps.

---

### User Story 29 — Operator feedback (thumbs + why) (Priority: P2)

On grounded answers and artefacts, users can leave **thumbs up/down + optional short why**. Feedback stores locally (assistant data) with session/artefact ids and coverage status — suitable for later eval — and does not send framework files or full prompts to third parties beyond existing disclosed model use. Users can export feedback JSON for maintainers.

**Why this priority**: Without a signal loop, grounding quality cannot be improved systematically.

**Independent Test**: Thumb down + why on abstain answer → stored locally with ids; export feedback file under assistant paths.

**Acceptance Scenarios**:

1. **Given** a grounded answer, **When** the user submits thumbs + why, **Then** feedback is stored locally with message/artefact ids.
2. **Given** stored feedback, **When** the user exports it, **Then** a file appears under assistant-owned outputs/data.
3. **Given** feedback submit, **When** network is observed under default settings, **Then** feedback is not phoned home to a Lemo SaaS (local product).

---

### User Story 30 — Guided journeys for Phases 2–7 (Priority: P2)

In addition to Phase 1, users can start guided journeys for **Phases 2–7** (strategic alignment through continuous evolution), each using the same engine as free chat and Phase 1: situation/scope/evidence/orient/apply/review steps appropriate to that phase, soft confirm, exit-to-chat preserving state. Journeys never invent framework content or disabled deliverables.

**Why this priority**: The framework is seven phases; Phase 1-only under-serves the roadmap after the pattern exists.

**Independent Test**: Start Phase 3 journey → steps listed → exit mid-flow → state retained; disabled generate still refuses.

**Acceptance Scenarios**:

1. **Given** the journey catalogue, **When** opened, **Then** Phases 1–7 are listed with framework-grounded titles.
2. **Given** Phase 2–7 selected, **When** started, **Then** a step sequence runs on the shared session engine.
3. **Given** a journey step needing an disabled capability, **When** reached, **Then** structured refuse appears — no fabricated deliverable.

---

### User Story 31 — Import agent packet / handoff in (Priority: P2)

Users can **import** a Lemo agent packet (or equivalent structured handoff JSON produced by Lemo dual-output / MCP export) into a new or existing session: restore deliverable refs, scope hints, coverage/refuse, and paths when valid. Invalid/foreign packets refuse clearly. Import does not execute arbitrary code and does not trust packet prose as framework authority without retrieval.

**Why this priority**: Dual-output was outbound-only; professional handoff is bidirectional between Client and MCP hosts.

**Independent Test**: Export packet from a gap artefact → import into fresh session → artefact/scope refs restored; corrupt JSON refuses.

**Acceptance Scenarios**:

1. **Given** a valid Lemo agent packet, **When** imported, **Then** the session links the referenced artefact/scope hints without regenerating falsely.
2. **Given** a malformed or non-Lemo payload, **When** import is attempted, **Then** the client refuses with a clear reason.
3. **Given** imported prose/claims, **When** shown, **Then** they are not upgraded to official framework citations without retrieval provenance.

---

### User Story 32 — Full local backup / restore (Priority: P2)

Users can create a **local backup archive** of operator state (sessions metadata, Working Contexts, unknowns notes refs, feedback, egress audit scrubbed, drafts, attachment metadata / allowlisted blobs as documented) and **restore** it on the same or another machine’s Lemo Client. Backup never includes `framework/` source and never silently overwrites without confirm. Aligns with base interest in export/backup of structured local data.

**Why this priority**: Professional operators need portability and disaster recovery beyond single-session autosave.

**Independent Test**: Create backup zip under assistant paths → restore to clean app DB → contexts/sessions reappear; cancel overwrite works.

**Acceptance Scenarios**:

1. **Given** existing contexts and sessions, **When** backup runs, **Then** an archive is written under assistant-owned storage.
2. **Given** a valid backup, **When** restore is confirmed, **Then** Working Contexts and session history are available again.
3. **Given** restore would overwrite, **When** not confirmed, **Then** no destructive replace occurs.
4. **Given** a backup archive, **When** inspected, **Then** it does not contain `framework/` Markdown source trees.

---

### User Story 33 — Reindex / update from UI (Priority: P2)

From client settings/ops, users can trigger **documented safe ops**: framework index rebuild/reingest status, health refresh, and **tags-only update checks** consistent with `007` (never silent overwrite of local mods). Progress and outcomes appear in UI; failures are actionable. Does not bypass content-hash local-mod protections.

**Why this priority**: Cold-start and drift are otherwise CLI-only; the product surface should expose safe ops.

**Independent Test**: Trigger reindex → status progresses → health reflects index; simulate local mod → update check warns, no silent overwrite.

**Acceptance Scenarios**:

1. **Given** a healthy install, **When** the user starts reindex from UI, **Then** progress is visible and health/index status updates on completion.
2. **Given** local modifications detected, **When** update check runs, **Then** the client warns and does not silently overwrite.
3. **Given** ops failure, **When** shown, **Then** the message includes a recovery hint (not a bare stack trace as primary UX).

---

### User Story 34 — Multi-product repo bindings (Priority: P2)

A Working Context or session may bind **multiple local product paths** (named products), each validated under existing repo_path rules. Gap analysis and Product-shows evidence can target a selected product or a labelled union. Bare remote URLs still refuse. Writes into any bound product tree remain forbidden.

**Why this priority**: Real orgs assess more than one checkout; single-path binding is too narrow.

**Independent Test**: Bind two absolute local paths → select product A for generate → evidence labelled to A; URL-only bind refuses.

**Acceptance Scenarios**:

1. **Given** a Working Context, **When** the user adds a second valid local path with a label, **Then** both bindings appear in working memory.
2. **Given** multiple bindings, **When** gap analysis runs for one selected product, **Then** Product-shows evidence is labelled to that product.
3. **Given** a bare remote URL as a binding, **When** added, **Then** it is refused.
4. **Given** generate succeeds, **When** product trees are inspected, **Then** no Lemo writes appeared there.

---

### User Story 35 — Confidential sensitivity banner (Priority: P1)

When an artefact or session is marked confidential/sensitive (existing sensitivity field or user toggle), the client shows a persistent **confidential banner** and applies stricter live-surface redaction consistent with product security posture. Export/PDF/agent packet warn before including sensitive bodies; user must confirm.

**Why this priority**: Assessment content is often confidential; buried sensitivity is unprofessional.

**Independent Test**: Mark artefact confidential → banner visible → PDF export asks confirm; MCP/index redaction posture unchanged for live surfaces.

**Acceptance Scenarios**:

1. **Given** a confidential artefact, **When** opened, **Then** a confidential banner is visible in the workspace chrome.
2. **Given** confidential content, **When** PDF or agent packet export is requested, **Then** the user must confirm before proceeding.
3. **Given** confidentiality cleared by the user, **When** the artefact is viewed, **Then** the banner is removed.

---

### User Story 36 — Generate-complete notification (Priority: P2)

When a long GapAnalysis (or other enabled generate) completes or fails while the window is in background, the client shows an **in-app completion state** and, when the OS allows and the user has opted in, a **desktop notification**. Notification does not include confidential bodies by default.

**Why this priority**: Operators multitask; watching a spinner is poor UX for real generates.

**Independent Test**: Start generate → background window → on complete, in-app badge/state updates; with opt-in, OS notification fires without confidential body.

**Acceptance Scenarios**:

1. **Given** a generate in progress, **When** it completes, **Then** the client surfaces a clear completion/failure state even if the artefact pane was not focused.
2. **Given** notification opt-in and OS permission, **When** generate completes, **Then** a desktop notification may appear without confidential body text by default.
3. **Given** opt-out, **When** generate completes, **Then** only in-app completion state is used.

---

### User Story 37 — Find-in-artefact and pin concepts (Priority: P2)

Users can **search within** the open artefact pane (find next/prev). Users can **pin** catalogue concepts or Dimensions/Phases to a session/context pinboard for quick reopen (passage/catalogue). Pins are local, not framework writes.

**Why this priority**: Long gap reports and repeated concept navigation need power-user affordances.

**Independent Test**: Open long MD artefact → find string → match highlighted; pin a concept → pinboard reopen works after reload.

**Acceptance Scenarios**:

1. **Given** an open artefact, **When** the user runs find, **Then** matches are navigable in-pane.
2. **Given** a catalogue concept, **When** pinned, **Then** it appears on the pinboard for the session/context.
3. **Given** pins stored, **When** `framework/` is inspected, **Then** no pin-related writes occurred there.

---

### User Story 38 — Matrix-unlocked deliverable panes (Priority: P2)

When the capability matrix **enables** additional deliverable types (e.g. ActionPlan, RACI), the client exposes the same artefact-pane / dual-output / PDF / compare patterns for those types without a redesign. While disabled, only refuse/spine applies — **no fake documents**. Schemas/validation still gate success.

**Why this priority**: Avoids a second client project when capabilities unlock; UI must be ready.

**Independent Test**: With GapAnalysis-only matrix → ActionPlan refuse; with test matrix enabling a stub type → pane generate path works or refuses on validation honestly.

**Acceptance Scenarios**:

1. **Given** a deliverable type disabled in the matrix, **When** requested from spine/palette, **Then** structured refuse appears and no document is invented.
2. **Given** a type newly enabled in the matrix with schema support, **When** generate succeeds, **Then** the artefact pane + dual output patterns work as for GapAnalysis.
3. **Given** enablement without schema/grounding readiness, **When** generate is attempted, **Then** validation/grounding failure is shown — not a silent success.

---

### User Story 39 — Accessibility baseline (Priority: P1)

Primary workflows meet an **accessibility baseline**: full keyboard reachability for primary actions (including palette), visible focus, semantic landmarks/headings for chat/panes/artefact, sufficient contrast for text/chrome, and screen-reader names for coverage badges, banners, and soft-confirm controls. Full WCAG certification programme is not required as a release gate, but baseline failures block ship.

**Why this priority**: Professional software is operable without pointer-only dead-ends; keyboard-only was incomplete without landmarks/contrast/SR names.

**Independent Test**: Keyboard-only walkthrough of situation → scope accept → open citation → open artefact find; axe/contrast checklist on first viewport + artefact pane.

**Acceptance Scenarios**:

1. **Given** keyboard-only input, **When** a reviewer completes situation → scope confirm → open artefact, **Then** all steps are reachable without a pointer.
2. **Given** coverage badge and confidential banner, **When** inspected by assistive tech (or equivalent audit), **Then** accessible names/roles exist.
3. **Given** first viewport and artefact chrome, **When** contrast is checked against the project baseline, **Then** text/chrome meet the documented threshold.

---

### User Story 40 — Model / subscriptions: Cursor · API key · local · paste config (Priority: P1)

Lemo Client provides **Settings → Model / subscriptions** (also first-run) as the **single place** to choose how conversational prose is powered. Operators often have **Cursor allowance**, **vendor API keys**, and/or **local models** — the UI supports all three, plus **pasteable config**.

#### Lane A — Cursor allowance (hosted)

- Operator selects **Use Cursor allowance**.
- Client is **workspace-first**: structured Lemo tools/panes run locally; **LLM tokens are spent in Cursor** when the operator continues the conversation there.
- UI provides: MCP install snippet for Cursor, status “Cursor host active”, and **Continue in Cursor** / handoff (opens or copies a packet/prompt bound to the current session so Cursor+MCP can proceed).
- Client does **not** scrape Cursor login, invent a Cursor billing API, or debit Cursor from inside the Client webview without Cursor.

#### Lane B — Any API key (cloud BYOK profiles)

- Named profiles with presets: Anthropic, OpenAI, OpenRouter, Azure OpenAI, Google AI Studio/Gemini API, Groq, Together, Fireworks, Custom OpenAI-compatible, …
- Fields: API key, optional base URL, model id, optional headers.
- Test connection · Active switch · trust strip shows profile name (not key).

#### Lane C — Local

- Presets: Ollama, LM Studio, or Custom OpenAI-compatible pointing at localhost.
- Key optional when the local server allows; Test connection required before Active.

#### Paste / provide config

- **Copy template** for each preset (commented example TOML/JSON).
- **Paste config** box: paste a full profile block to create/update in one step (may include key).
- **Export config**: redacted by default; include-secret only after confirm.
- Starter templates ship in Settings + docs (Anthropic, OpenAI, OpenRouter, Ollama).

#### Shared rules

- Switch Active lane/profile anytime; multiple API/local profiles may exist; Cursor lane is a mode alongside them.
- Secrets only in assistant-owned local config; never `framework/`; never echoed in logs/audit bodies.
- No ChatGPT.com / Claude.ai cookie login.
- No Active API/local profile and Cursor lane off → structured flows still work; prose degraded/templated.
- LLM/Cursor prose never overrides grounding abstain/partial/covered.

**Why this priority**: One Settings surface must match how people actually pay for models — Cursor subscription, API keys, or local — without lying about auto-billing.

**Independent Test**: (1) Cursor lane → MCP snippet + Continue in Cursor handoff; (2) paste OpenRouter-style config → profile Active → test ok; (3) Ollama local profile Active; (4) no Cursor cookie SSO.

**Acceptance Scenarios**:

1. **Given** Settings → Model / subscriptions, **When** opened, **Then** three lanes are visible: Cursor allowance · API key profiles · Local.
2. **Given** Cursor allowance lane selected, **When** the user views setup, **Then** they get a Cursor MCP snippet and a Continue-in-Cursor / handoff action for the current session — without Client-side Cursor password/SSO scrape.
3. **Given** Cursor lane active, **When** structured gap/explain runs in Client, **Then** those use cases still run locally; trust strip shows Cursor host mode.
4. **Given** Paste config with a valid API or local template, **When** applied, **Then** a named profile is created/updated and can be set Active.
5. **Given** Copy template for a preset, **When** copied, **Then** the clipboard contains an editable example the user can paste back.
6. **Given** an API or local profile Active with valid credentials, **When** Test connection runs, **Then** success/failure shows without printing the raw key.
7. **Given** multiple API/local profiles, **When** Active changes, **Then** prose turns and egress labels follow the Active profile; trust strip shows its name.
8. **Given** Export config (default), **When** saved, **Then** secrets are redacted unless the user confirmed include-secret.
9. **Given** no Active API/local profile and Cursor lane off, **When** explain/gap/catalogue run, **Then** structured flows still work.
10. **Given** Settings, **When** seeking ChatGPT.com/Claude.ai cookie login, **Then** that path does not exist.
11. **Given** abstain grounding with any lane, **When** prose is produced in Client (or handoff packet is built), **Then** abstain status is preserved and framework invention remains forbidden on the Client path.

---

### User Story 41 — Lemo Client design system (minimal white, border-first) (Priority: P1)

The Client ships with a **documented design system** and implements **all UI** against it: color, typography, spacing, radius, border, elevation, motion, logo/favicon, and components (buttons, inputs, selects, toggles, tabs, links, badges/coverage chrome, banners, soft-confirm, command palette, panes, tables/lists, artefact viewer, empty/loading/error states, focus rings).

**Visual direction (locked):**
- **Minimal, pure white** canvas (`#FFFFFF`), Apple-like calm clarity for 2027.
- Secondary surfaces: very light gray (e.g. `#F5F5F7` / `#FAFAFA`) — not cream, not purple gradients.
- Text: near-black primary; secondary muted gray; never low-contrast gray-on-gray for critical labels.
- **Border-first structure:** panes, inputs, and lists use **1px solid borders**; separators are hairlines.
- **Shadows:** none by default; at most one optional hairline elevation for menus/popovers — **no** multi-layer soft shadows, **no** glow.
- **Transparency / blur / glass:** avoided for primary chrome (no frosted glass nav).
- **Radius:** 6–8px for controls and panels; **not** pill/`rounded-full` for primary buttons.
- **Typography:** Geist Sans (UI) + Geist Mono (paths, citations, config) — or equivalent locked neo-grotesk + mono; **forbidden as brand UI:** Inter, Roboto, Arial, undifferentiated system-ui-only stacks.
- **Spacing:** 4px base scale (4/8/12/16/24/32/48).
- **Accent:** one brand accent derived from the Lemo mark (not purple-as-default AI chrome); used sparingly for primary actions and focus.
- **Logo:** `assistant/assets/lemo.png` on first viewport / about; **favicon / app icon:** `lemo-icon-256.png`.
- **Density:** airy but not sparse emptiness — workspace panes readable; avoid dashboard widget clutter (FR-018 / US17).

**Component rules (minimum):** primary/secondary/ghost/danger buttons; text inputs & textareas; selects; checkboxes/switches; tabs; links; coverage badges (covered/partial/abstain); confidential banner; soft-confirm bar; command palette; scrollable panes; artefact markdown/mermaid; citation chips; empty/loading/error; focus-visible rings meeting a11y baseline (US39).

**Why this priority**: Without a locked system, each story invents chrome and the product will look like generic AI SaaS instead of Lemo.

**Independent Test**: Design-system doc/tokens exist under assistant Client paths; first viewport + settings + artefact pane use only system tokens; spot-check no purple gradient theme, no heavy shadow stack, logo+favicon present.

**Acceptance Scenarios**:

1. **Given** the Client repo, **When** designers/engineers open the design system artifact, **Then** tokens for color, type, space, radius, border, elevation, and motion are listed with values.
2. **Given** first viewport, **When** inspected, **Then** background is pure white (or documented near-white), Lemo logo is visible, and typography uses the locked font family — not Inter/Roboto/Arial as the brand face.
3. **Given** primary panes (chat, scope, artefact), **When** inspected, **Then** separation is via borders/spacing — not card shadows or glass.
4. **Given** primary buttons and inputs, **When** inspected, **Then** radius is in the 6–8px band and primary actions are not pill-shaped by default.
5. **Given** favicon / browser tab, **When** the Client is open, **Then** the Lemo icon from brand assets is used.
6. **Given** a new UI control added in a later story, **When** reviewed, **Then** it reuses system components/tokens rather than one-off hex colors and fonts.
7. **Given** dark-mode or glassmorphism as the default look, **When** ship checklist runs, **Then** that default fails — light minimal white is the required default.

---

### Edge Cases

- Assistant runtime starts slowly or restarts mid-session → client retries/reconnects with visible state; does not invent answers offline.
- User sends empty or whitespace-only input → blocked with gentle guidance.
- User switches scope mid-deliverable generation → generation either completes against prior agreed scope or cancels cleanly with an explicit message (no mixed-scope artefact).
- Very long reports → artefact pane remains usable (scroll/structure); chat does not become an unreadable wall of markdown alone.
- Confidential / sensitive assessment content → client respects existing sensitivity/redaction posture for live surfaces; does not phone home with assessment bodies beyond disclosed model use.
- Capability matrix changes between sessions → disabled types refuse; UI does not cache “enabled” forever without refresh.
- Local path missing, unreadable, or outside allowlisted roots → clear refuse; no privilege escalation UX.
- User pastes framework text and asks Lemo to “confirm it’s official” when it is not retrieved → client does not upgrade pasted text to official framework authority without retrieval provenance.
- Map selection of many Dimensions at once → soft confirm / warn; do not silently accept unbounded mega-scope.
- Working Context default `repo_path` becomes invalid → bind refuse on use; context editable; no crash.
- Guided journey vs free chat conflict → single session state machine; journey is a mode, not a fork of truth.
- User-provided unknown answers → labelled user-provided; never shown as framework citations.
- Agent packet for refused capability → packet carries refuse, not an empty successful doc.
- Narrow viewports → panes stack without dropping Unknowns or coverage chrome; chat-only mode is not an acceptable permanent fallback for this feature’s ship bar.
- Passage viewer for deleted/moved framework path → unavailable state; no invent.
- Glossary miss → “not in glossary”; no invent.
- Evidence attachment symlink escape / path outside allowlist → refuse.
- Compare across different Working Contexts without explicit user choice → refuse or require confirm.
- PDF export while artefact validation failed → refuse; no pretty false report.
- Autosave disk full → visible error; do not silently continue as if saved.
- Egress log growth → retain until user deletes (align app retention default); provide clear clear-log action.
- Skill invoke that requests disabled deliverable → refuse via matrix.
- Feedback with empty why on thumbs down → allowed but optional prompt to add why.
- Import packet with path to missing artefact → link soft-fail with unavailable state; no invent.
- Backup restore version skew → refuse or migrate with explicit warning.
- Reindex while generate running → queue or serialize with clear message; no corrupt half-index UX.
- Multi-product bind with overlapping paths → allow with labels; evidence must stay labelled.
- Notification permission denied → fall back to in-app completion only.
- Find with no matches → empty state, not error.
- Matrix flips mid-session enabling a type → refresh spine; do not assume stale refuse forever.
- Accessibility: modal soft-confirm traps focus until resolved; Esc dismisses where safe.
- Invalid API key → test/connection fails clearly; prior structured turns unaffected.
- OpenAI-compatible base URL unreachable → fail with recovery hint; no hang as success.
- User pastes key into chat input by mistake → treat as normal text unless they save in Settings; warn in docs not to paste keys into situations.
- Switching **active profile** mid-session → new turns use new config; egress label updates.
- Local OpenAI-compatible server (e.g. Ollama) with empty key if server allows → permitted when preset/custom allows and test passes.
- Duplicate profile names → refuse or auto-suffix; never silently overwrite another profile’s secret.
- Active profile deleted → clear active / require pick another; structured-only until a valid active profile exists.
- User expects ChatGPT Plus web login to work without an API key → Settings honesty copy + refuse path; no cookie scrape.
- Cursor lane + API profile both configured → Active **lane** wins for prose routing; Settings shows which is driving chat; structured tools always local.
- Paste config invalid/malformed → refuse with field errors; do not partially save secrets blindly.
- Continue in Cursor when Cursor not installed → clear recovery (install/open instructions + copy packet).
- Long artefact markdown → design system typography/measure still readable; no shadow “card stack” for each heading.
- Forced-colors / high-contrast OS → borders and focus rings remain visible (pair with US39).
- Brand accent on pure white → must meet contrast for primary button label (US39).

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: Product MUST provide a **Lemo-native client surface** that runs locally with the Lemo assistant runtime and does not require Claude Desktop or Cursor for the primary client journeys in this spec.
- **FR-002**: MCP (Claude Desktop, Cursor, Inspector, and future hosts) MUST remain a supported access path; introducing the client MUST NOT remove or break the stdio MCP adapter contract for shipped tools.
- **FR-003**: The client MUST use Lemo application capabilities for framework search, explain, catalogue, skills, capabilities, deliverables, health, and diagnostics — it MUST NOT re-implement a parallel ungrounded “framework brain.”
- **FR-004**: Primary entry MUST be natural-language **situation / goal / problem** (no mandatory role picker), consistent with `product-ux.md`.
- **FR-005**: After situation intake, the client MUST present a **scope proposal** with rationale and **soft confirm** actions (accept / narrow / broaden) before treating scope as agreed for deep application.
- **FR-006**: Answers to framework-specific asks MUST surface an explicit **coverage state**: covered, partial, or abstain.
- **FR-007**: Covered and partial answers MUST provide **inspectable source citations**; abstain MUST NOT supply general-knowledge guidance as framework doctrine.
- **FR-008**: Inferred relationships MUST be labelled **inferred** whenever shown in the client.
- **FR-009**: The client MUST present **GapAnalysis** (when enabled) as a first-class **artefact** (human-readable preview + access to durable export), not only as chat text.
- **FR-010**: Disabled or unsupported deliverable/capability requests MUST show **structured refuse** reasons from the capability matrix — never a fabricated document.
- **FR-011**: The client MUST present **catalogue browse/related** and **skills discovery** as dedicated presentation affordances users can open without decoding raw tool dumps.
- **FR-012**: Users MUST be able to supply a **local product path** for repo-grounded assessment under existing Lemo rules; bare remote URLs without a local path MUST be refused in the client UI.
- **FR-013**: The client MUST NOT write into `framework/` or `presentation/`, and MUST NOT write into the assessed product tree.
- **FR-014**: The client MUST support **session history** for prior conversations in this feature’s ship scope.
- **FR-015**: The client MUST expose an **outputs library** (or equivalent) over Lemo’s known exports index so users can reopen past GapAnalysis artefacts.
- **FR-016**: The client MUST show **health/trust** status for the local assistant/framework readiness and a **cloud-model disclosure** when inference may leave the machine.
- **FR-017**: Presentation MUST support adapting **depth/format** to the task (executive overview, practice explanation, technical diagram, template/checklist, working document) without requiring a job title.
- **FR-018**: Visual quality bar: the first viewport and conversation chrome MUST read as one branded Lemo composition — calm, readable, artefact-aware — not a dashboard of widgets and not an unbranded generic chat clone.
- **FR-019**: Client packaging and docs MUST live under **`assistant/`** paths (constitution); install docs MUST cover running the client beside the assistant runtime.
- **FR-020**: The client MUST preserve meaning between structured deliverable data and human presentation (same underlying result as exports agents already consume).
- **FR-021**: The client MUST show a persistent **working memory** surface for the active session: agreed scope (or not confirmed), last coverage state, evidence binding, framework version / local-mod caution, presentation level, last artefact reference, and active Working Context name when set.
- **FR-022**: The client MUST provide a **Twelve Dimensions × Seven Phases orientation map** driven by agreed scope and artefact in-scope concepts; it MUST NOT invent maturity scores the framework did not compute.
- **FR-023**: Explain and assessment presentations MUST support a **Framework says | Product shows | Unknown** separation so framework context is never labelled as product coverage.
- **FR-024**: The client MUST maintain an explicit **Unknowns / need-from-you** list (framework gaps, abstentions, missing user inputs) with empty-state honesty and user-provided labelling when the user answers.
- **FR-025**: Presentation level MUST be a **first-class user control** (all five levels), sticky on the session, overridable independently of job title; inference may suggest but MUST NOT remove the control.
- **FR-026**: The client MUST offer **guided journeys for Phases 1–7** using the same application engine as free chat, with exit-to-chat preserving state (Phase 1 remains the reference pattern).
- **FR-027**: The client MUST support durable local **Working Context** profiles (name, org/product label, notes/constraints, default repo_path, default presentation level, optional scope hints) selectable when starting sessions.
- **FR-028**: For artefacts (and abstain-safe grounded answers), the client MUST offer **dual output**: human artefact view and an **agent packet** copy derived from the same underlying data without meaning drift.
- **FR-029**: The client MUST present a **next-step / capability spine** from `capability_list`: enabled vs refused/disabled with reasons; MUST NOT generate disabled deliverable types.
- **FR-030**: The shipped UI MUST implement the **canonical workspace composition** defined in this spec (brand/trust/working memory; situation + presentation level; chat shell; scope/map/unknowns; artefact + dual output; Framework|Product|Unknown). Chat-only is not an acceptable ship bar for this feature.
- **FR-031**: User-provided notes answering unknowns MUST be labelled **user-provided** and MUST NOT be presented as official framework citations.
- **FR-032**: Map and journey interactions that expand scope MUST still pass through soft confirm when consequential (no silent mega-scope acceptance).
- **FR-033**: Citations MUST open a **read-only framework passage viewer** (path, heading, content or unavailable); viewer MUST NOT write `framework/`.
- **FR-034**: The client MUST offer **glossary/term definitions** from framework glossary/catalogue when available, and MUST NOT invent definitions for missing terms.
- **FR-035**: The client MUST provide a **templates gallery** over readable framework templates and create working copies only under assistant-owned paths.
- **FR-036**: Users MUST be able to attach **user-provided evidence** (notes/files per allowlist) labelled user-provided; attachments MUST NOT be presented as official framework citations.
- **FR-037**: Users MUST be able to **compare two GapAnalysis artefacts** within a Working Context as a structured diff without invented maturity scores.
- **FR-038**: Users MUST be able to export artefacts to **PDF or print-ready** stakeholder form from the same structured data (no meaning drift).
- **FR-039**: First launch / unhealthy state MUST present a **setup checklist** (framework, index/health, optional LLM key, disclosure) before or alongside first situation entry.
- **FR-040**: Situation text and in-progress drafts MUST **autosave** under assistant-owned storage with restore-on-launch; MUST NOT write `framework/` or assessed product trees.
- **FR-041**: Cloud model use MUST append a **scrubbed egress audit** entry viewable in settings; full prompt/passage bodies MUST NOT be stored in the audit log by default.
- **FR-042**: The client MUST provide a **command palette** reachable by keyboard for primary workspace actions, respecting enable/refuse.
- **FR-043**: Curated skills MUST be **invocable** as guided micro-flows using existing use cases; invoke MUST refuse when grounding/refs/tools are insufficient.
- **FR-044**: Users MUST be able to submit **local thumbs ± why** feedback on answers/artefacts and export feedback for maintainers without a Lemo SaaS phone-home.
- **FR-045**: The journey catalogue MUST include **Phases 2–7** in addition to Phase 1, each as guided flows on the shared session engine without inventing disabled deliverables.
- **FR-046**: Users MUST be able to **import** a valid Lemo agent packet / structured handoff into a session; invalid payloads MUST refuse; imported claims MUST NOT become framework citations without retrieval.
- **FR-047**: Users MUST be able to **backup and restore** operator local state (sessions, contexts, feedback, drafts, scrubbed audit, attachment metadata/blobs as documented) under assistant-owned paths, with confirm before overwrite; backups MUST NOT include `framework/` source trees.
- **FR-048**: The client MUST expose **safe ops UI** for reindex/health refresh and tags-only update checks consistent with packaging/`007` rules (no silent overwrite of local mods).
- **FR-049**: Working Contexts/sessions MUST support **multiple named local product bindings**, each under existing repo_path refuse rules; evidence and generates MUST label which product they target.
- **FR-050**: Confidential/sensitive artefacts and sessions MUST show a persistent **confidential banner**; export/PDF/agent packet of sensitive bodies MUST require explicit confirm.
- **FR-051**: Long-running generate completion/failure MUST update in-app state when unfocused; optional OS notification MAY fire when opted in and MUST NOT include confidential bodies by default.
- **FR-052**: Artefact pane MUST support **find-in-artefact**; users MUST be able to **pin** concepts/Dimensions/Phases locally for quick reopen without writing `framework/`.
- **FR-053**: When the capability matrix enables additional deliverable types with schema support, the client MUST reuse artefact/dual-output/PDF patterns for those types; while disabled, MUST only refuse — never fabricate.
- **FR-054**: Ship MUST meet an **accessibility baseline**: keyboard reachability for primary flows, visible focus, landmarks/headings, contrast threshold, and accessible names for coverage/confidential/soft-confirm controls (full WCAG certification programme not required as gate).
- **FR-055**: Lemo Client MUST provide **Settings → Model / subscriptions** (and first-run) with three lanes — **(A) Cursor allowance (host/handoff)**, **(B) any API-key cloud profiles**, **(C) local compatible** — plus **Copy template / Paste config / Export config** for profiles; named profiles with curated presets + Custom OpenAI-compatible; Test connection; Active profile/lane on trust strip (never raw key); local secret storage under assistant-owned config; MUST NOT scrape Cursor/ChatGPT/Claude.ai logins; Cursor lane MUST spend LLM tokens only via Cursor+MCP handoff (Client remains workspace UI); MUST allow structured Lemo use with no API/local profile; LLM MUST NOT override grounding coverage/abstain.
- **FR-056**: Lemo Client MUST ship and follow a **documented design system** (tokens + component rules): pure-white minimal light default; **border-first** (1px borders over shadows); **minimal/no shadow** and **no glass/blur primary chrome**; radius 6–8px (no default pill primary buttons); spacing on a 4px scale; locked neo-grotesk + mono fonts (**not** Inter/Roboto/Arial as brand UI); single restrained brand accent; logo from `assistant/assets/lemo.png`; favicon/app icon from `lemo-icon-256.png`; shared components for buttons, inputs, badges, banners, panes, palette, artefact chrome, empty/loading/error, and focus rings; later UI MUST reuse tokens — no one-off visual dialects.

### Key Entities

- **Client Session**: A local conversation thread with situation text, messages, agreed scope, timestamps, optional linked artefacts, presentation level, journey mode, and Working Context ref.
- **Working Memory Snapshot**: Derived view of what Lemo knows now (scope, coverage, evidence, framework version, local mods, capabilities summary, last artefact, context name).
- **Scope Proposal**: Suggested framework areas with rationale and confirm state (proposed / accepted / narrowed / broadened).
- **Grounded Answer**: Reply payload with coverage state, claims, citations, and optional gaps list.
- **Citation**: Reference to framework material (path/heading/passage identity as already exposed by Lemo) suitable for inspection in UI.
- **Passage View**: Read-only framework section payload for the citation viewer.
- **Glossary Tip**: Term + grounded short definition + source; or not-in-glossary.
- **Template Ref**: Framework template path/title for gallery; working copy points to assistant-owned draft/output.
- **Evidence Attachment**: User-provided note/file metadata + label; allowlist outcome.
- **Artefact Compare View**: Pair of artefact ids + structured diff sections.
- **Stakeholder Export**: PDF/print job metadata linked to artefact id.
- **Setup Checklist State**: Per-gate pass/fail/skip for first-run.
- **Draft Autosave**: Serialized draft blob + session association + timestamps.
- **Egress Audit Entry**: Scrubbed cloud-use record (time, purpose, provider label, session id).
- **Command Palette Action**: Id, label, enable/refuse binding.
- **Skill Invocation**: Skill id + micro-flow step state on a session.
- **Operator Feedback**: thumbs, why, target ids, coverage status, created_at.
- **Evidence Split View**: FrameworkSays items · ProductShows items · Unknown items for a turn or artefact.
- **Unknown Item**: gap | abstain | need_from_user; status open | user_provided | dismissed; optional user note.
- **Orientation Map State**: Highlights for Dimensions 1–12 and Phases 1–7 from scope + artefact concepts; no invented scores.
- **Presentation Level**: executive | practice | diagram | checklist | working_document.
- **Guided Journey**: Named path for Phases 1–7 with ordered steps and session linkage.
- **Working Context**: Durable local profile (org/product, defaults, constraints, multi-product binds).
- **Product Binding**: Named absolute local path + validation outcome within a context/session.
- **Agent Packet Import**: Validated inbound handoff → session/artefact links.
- **Local Backup Archive**: Portable archive of operator state (documented contents).
- **Ops Job**: reindex | health_refresh | update_check with status/progress.
- **Confidential Banner State**: on/off derived from sensitivity + user toggle.
- **Completion Notification**: in-app and optional OS notify records.
- **Artefact Find Match**: query + offsets in open artefact.
- **Pinned Concept**: local pinboard entry (concept/dimension/phase ids).
- **Unlocked Deliverable View**: artefact patterns bound to matrix-enabled types.
- **Artefact View**: Human presentation of a deliverable (GapAnalysis first) bound to export identity and validation/grounding outcome.
- **Agent Packet**: Structured copy payload for agents (ids, paths, coverage/refuse, framework refs) from the same underlying result.
- **Capability Spine Item**: Enabled or refused capability with reason and optional “natural follow-on” label (informational only).
- **Catalogue View Model**: Concept list/detail/related with provenance and inferred labels.
- **Skill Suggestion**: Ranked skill with purpose, applicability, framework refs.
- **Local Assessment Binding**: User-supplied local product path + policy outcome (accepted / refused).
- **Trust Strip**: Health + disclosure + runtime connectivity state + LLM configured yes/no (never shows raw key).
- **LlmProviderProfile**: id, name, preset_id | custom, base_url?, model_id, headers?, key_present, created_at, updated_at; secret not returned on read by default.
- **LlmLane**: `cursor_host` | `api_profile` | `local_profile` | `none`.
- **LlmActiveSelection**: lane + active_profile_id | none.
- **LlmConfigDocument**: pasteable/exportable TOML or JSON profile (optional secret).
- **CursorHandoffPacket**: session-bound prompt/packet + MCP snippet for Continue in Cursor.
- **LlmConnectionTestResult**: ok | fail + message (no key echo).
- **Provider Preset**: id, label, fields_required, default_base_url?, template_body, docs_hint.
- **Design Token Set**: color, typography, space, radius, border, elevation, motion, z-index.
- **Design System Component Spec**: name, variants, states (default/hover/focus/disabled), token bindings.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: A new operator can open Lemo Client, describe a situation, complete scope confirm, and receive a grounded answer **in under 5 minutes** on a healthy local install (timed walkthrough).
- **SC-002**: In a fixed evaluation set of ≥10 framework questions (mix of covered / partial / uncovered), **100%** of uncovered items show abstain in the client with **0** answers that present general knowledge as framework-backed.
- **SC-003**: In usability review with ≥5 target users (EM/lead/IC), **≥80%** can locate citations and explain the coverage state without facilitator help.
- **SC-004**: On a successful GapAnalysis run from the client, **100%** of reviewers can view the human-readable artefact in-pane and open/find the durable export without using an MCP host.
- **SC-005**: Bare remote URL assessment attempts are refused in the client in **100%** of scripted tries; valid local path runs do not create files under the product tree or `framework/`.
- **SC-006**: After ship, MCP stdio smoke for existing shipped tools still passes (client introduction does not regress the agent path).
- **SC-007**: First-viewport brand test: with navigation chrome ignored, **≥4/5** reviewers still identify the product as Lemo (not a generic assistant) from brand + composition alone.
- **SC-008**: Install docs enable a cold start (assistant + client) on at least one supported desktop OS without undocumented steps (checklist walkthrough).
- **SC-009**: In the same usability set (≥5 users), **≥80%** can point to agreed scope and evidence binding on the working memory strip without facilitator help.
- **SC-010**: After a local gap run, **100%** of scripted reviews show Framework vs Product vs Unknown separation with **0** framework-context items labelled as product covered.
- **SC-011**: **100%** of partial/abstain fixtures populate the Unknowns panel (or explicit empty only when truly none); user-provided answers remain labelled user-provided in **100%** of scripted checks.
- **SC-012**: **100%** of five presentation levels are selectable; switching level changes depth/format for the same scope in a recorded walkthrough.
- **SC-013**: Phase 1 guided journey completes situation → scope → (optional evidence) → gap → review on a healthy install; mid-exit preserves session state in **100%** of scripted tries; journey catalogue lists Phases 1–7.
- **SC-014**: Working Context create → new session inherit defaults → restart client → context still listed: **100%** on scripted durable-storage check.
- **SC-015**: Agent packet for a GapAnalysis shares deliverable id and export paths with the human artefact in **100%** of scripted compares; abstain packets never invent framework answers.
- **SC-016**: Layout acceptance: ship checklist confirms canonical composition surfaces are present; chat-only build fails the checklist.
- **SC-017**: Orientation map highlights agreed Dimension/Phase scope in **100%** of fixtures that name them; **0** invented maturity percentages without framework criteria.
- **SC-018**: In scripted citation opens, **100%** of available citations open a passage viewer or explicit unavailable state; **0** writes under `framework/`.
- **SC-019**: Glossary activation on known terms shows a sourced definition in **100%** of glossary fixtures; unknown terms never invent definitions.
- **SC-020**: Template gallery start creates a working copy under assistant paths in **100%** of scripted tries with `framework/` unchanged.
- **SC-021**: User-provided attachments appear labelled user-provided in **100%** of attach fixtures; **0** appear as official framework citations.
- **SC-022**: Compare of two context-linked gap artefacts shows structured differences in **100%** of fixtures; single-artefact compare refuses cleanly.
- **SC-023**: PDF/print export of a valid artefact succeeds in a timed walkthrough and matches artefact id/title with the in-app view.
- **SC-024**: First-run checklist blocks or degrades understandably when framework is missing; healthy path reaches situation entry without undocumented steps.
- **SC-025**: Draft restore after forced restart recovers situation text in **100%** of autosave fixtures.
- **SC-026**: Cloud LLM turns create scrubbed audit entries in **100%** of fixtures; default audit entries omit full prompt bodies.
- **SC-027**: Command palette opens via keyboard and reaches generate-gap or its refuse state in a recorded walkthrough.
- **SC-028**: Skill invoke on a grounded curated skill completes ≥1 micro-flow step; ungrounded skill invoke refuses in **100%** of negative fixtures.
- **SC-029**: Thumbs feedback stores locally with target ids in **100%** of fixtures; default settings do not phone home feedback to a Lemo SaaS.
- **SC-030**: Journey catalogue exposes Phases 1–7; starting Phase 4 (or any of 2–7) enters a guided flow on the shared engine in **100%** of scripted checks.
- **SC-031**: Valid agent-packet import restores artefact/scope refs in **100%** of round-trip fixtures; corrupt packets refuse in **100%** of negative fixtures.
- **SC-032**: Backup → restore on clean local state recovers Working Contexts in **100%** of fixtures; unconfirmed overwrite does not destroy data; archives contain no `framework/` tree.
- **SC-033**: UI reindex completes with updated health/index signal in a walkthrough; local-mod update check never silently overwrites in **100%** of mod fixtures.
- **SC-034**: Two named local product bindings can be added; generate targeted at one labels Product-shows to that product in **100%** of fixtures; remote URL binds refuse.
- **SC-035**: Confidential artefacts show a banner in **100%** of sensitivity fixtures; PDF/agent export requires confirm before including sensitive bodies.
- **SC-036**: Generate completion updates in-app unfocused state in **100%** of fixtures; opted-out users never require OS notification for success criteria.
- **SC-037**: Find-in-artefact navigates matches on a long fixture report; pins reopen after restart in **100%** of pin fixtures without `framework/` writes.
- **SC-038**: Disabled deliverable types refuse without documents in **100%** of matrix fixtures; enabling a type with schema reuses artefact/dual-out patterns in a test-matrix walkthrough.
- **SC-039**: Keyboard-only primary path (situation → scope → artefact) passes; coverage/confidential controls have accessible names; contrast baseline checklist passes on first viewport + artefact chrome.
- **SC-040**: Settings shows three lanes (Cursor · API · Local); Cursor lane provides MCP snippet + Continue-in-Cursor handoff without SSO scrape; Paste config creates an Active-capable profile; Copy template works for ≥1 preset; ≥2 API/local profiles switch Active with trust-strip name and no key echo; Export defaults to redacted secrets; no ChatGPT/Claude.ai cookie login; abstain preserved on Client LLM path in **100%** of abstain fixtures.
- **SC-041**: Design-system artifact lists required tokens; first viewport is pure-white minimal with Lemo logo; panes use borders not shadow stacks; primary controls use 6–8px radius (not pills); brand font is not Inter/Roboto/Arial; favicon is Lemo icon; visual checklist rejects purple-gradient/glass default and multi-layer shadows.

## Assumptions

- Target users are engineering managers, tech leads, and senior ICs applying the Lemo framework; they may not live in Cursor all day.
- Lemo assistant capabilities through `006`–`008` (and ideally `009` fidelity) are the backend contract; this feature is presentation + orchestration UX, not a new knowledge authority.
- Local single-operator use; no multi-tenant auth, billing, or public hosted SaaS in this feature.
- **Model / subscriptions** Settings is the single config surface: Cursor host lane (allowance spent in Cursor), API-key profiles, and local profiles; pasteable config templates included.
- “Various subscriptions” means Cursor IDE allowance via handoff **or** vendor API keys / compatible endpoints — not browser session hijacking of ChatGPT/Claude/Cursor consumer logins.
- “Any LLM” means curated presets + OpenAI-compatible custom base URL, not every vendor-specific SDK.
- Model inference may use a cloud or local-compatible provider; disclosure mirrors MCP path when cloud. Fully local LLM is optional via Ollama/LM Studio/compatible base URL, not a bundled model download requirement.
- GapAnalysis remains the only required E2E deliverable artefact until the capability matrix enables more types; US38 prepares panes for unlock without fabricating early.
- Map data for 12 Dimensions and 7 Phases is derived from framework structure / catalogue / manifest — not freehand marketing graphics disconnected from ids.
- Phases 1–7 journeys share one engine; step content is phase-appropriate but not a second brain.
- Templates gallery reads framework templates read-only; working copies are assistant-owned.
- Passage viewer uses existing framework reader allowlists.
- PDF/print may use OS print or a generated PDF under `assistant/outputs/`; either satisfies FR-038.
- Backup format is versioned and documented at plan/tasks; restore across major skew may refuse with message.
- Ops UI wraps existing `007` semantics (tags-only updates, local-mod hash) — does not invent a new update channel.
- OS notifications require user opt-in and may be unavailable on some platforms — in-app completion remains authoritative.
- Feedback and egress logs are local operator tools, not a telemetry SaaS.
- Accessibility baseline thresholds are documented in plan/quickstart; formal WCAG certification audit is optional later.
- `presentation/` repo folder remains untouched; “presentation” in this spec means assistant output depth/format and client UI.
- Constitution path rule: client code and Speckit/AWP artefacts stay under `assistant/`. A root-level `client/` package is **not** assumed.
- Claude Desktop remains a supported conversational MCP client; this feature adds a Lemo-branded primary *product* surface without deleting MCP primacy for agents.
- Mobile-native apps are out of scope; desktop (and responsive desktop-width web UI if chosen at plan) is enough — narrow viewports stack panes, they do not drop Unknowns/coverage.
- Internationalisation beyond English is out of scope for this feature.
- Design system default lock (Geist Sans/Mono or documented equivalent) may be swapped only by updating the design-system artifact — not per-screen.
- **One feature file**: all client-surface scope lives in `010` (US1–US41); do not spawn `011` for the same surface.

## Out of scope

- Replacing or removing the MCP server.
- Building a general-purpose coding agent (IDE pair-programmer) competing with Cursor.
- Scraping Cursor / ChatGPT.com / Claude.ai consumer logins or browser cookies as a substitute for API credentials or Cursor host handoff.
- Claiming Lemo Client can debit Cursor allowance without the operator using Cursor (no fake Cursor billing API).
- External PM/backlog write-back.
- Inventing framework content or a general-knowledge mode.
- Generating ActionPlan / RACI / other disabled deliverables before the capability matrix enables them.
- Fabricated maturity score dashboards disconnected from framework criteria.
- Hosted multi-tenant cloud service, SSO, or org admin consoles.
- Full-repo unbounded RAG beyond existing assessment allowlists.
- Rewriting `framework/` or touching `presentation/`.
- Throwaway prototype track that skips tests, security review, or docs.
- Chat-only MVP that omits US1–US41 surfaces.
- Ad-hoc per-screen visual dialects; purple-gradient “AI” themes; glassmorphism as default chrome; multi-layer shadow systems; Inter/Roboto/Arial as the brand UI face.
- A separate Speckit feature (`011+`) that merely continues this same client surface (keep one specs).
- Storing full prompt/passage bodies in egress audit by default.
- Phoning operator feedback to a Lemo cloud service.
- Silent overwrite of local modifications on update.
- Formal WCAG certification programme as a hard release gate (baseline SC-039 still required).

## Dependencies

- Shipped: `003` grounding, `004` hex/MCP, `005` catalogue/skills, `006` capabilities/deliverables, `007` packaging/health/updates, `008` local repo assessment.
- Strongly preferred before US4/US6/US10 polish: `009` gap evidence fidelity (so split/artefact panes do not teach false Dimension mapping).
- Constitution principles I–VI; any change to allow monorepo-root `client/` needs an explicit constitution amendment before plan assumes that path.
- `product-ux.md` §2.4 updated to match Working Context **in scope** for this feature.
- Framework glossary + templates + phase docs readable via existing RO framework access.

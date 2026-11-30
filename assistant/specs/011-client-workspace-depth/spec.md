# Feature Specification: Client workspace depth

**Feature Branch**: `011-client-workspace-depth`  
**Created**: 2026-11-28  
**Status**: **Shipped (engineering)** 2026-11-28 — remaining harden closed; human SC confirmatory open — see [VERIFICATION.md](./VERIFICATION.md)  
**Plan**: [`plan.md`](./plan.md) · [`research.md`](./research.md) · [`data-model.md`](./data-model.md) · [`contracts/client-workspace-depth.md`](./contracts/client-workspace-depth.md) · [`quickstart.md`](./quickstart.md) · [`tasks.md`](./tasks.md)  
**Chronology**: Delivery Phase **10** (depends on `010` engineering ship\*)  
**Input**: Close the remaining **010 VERIFICATION asterisks**: mid-workspace density, real Phase journeys, skill micro-flows, first-class Unknowns resolve UX, keyboard/motion polish, and packaged human brand/usability review kits — without inventing framework content or reopening MCP primacy.

**Depends on**: [`../010-lemo-client-surface/spec.md`](../010-lemo-client-surface/spec.md) · VERIFICATION: [`../010-lemo-client-surface/VERIFICATION.md`](../010-lemo-client-surface/VERIFICATION.md)  
**Design**: Program [`../001-lemo-full-product/spec.md`](../001-lemo-full-product/spec.md) · UX [`../../docs/product-ux.md`](../../docs/product-ux.md)  
**Constitution**: Framework authority, abstain honesty, Speckit defines / AWP ships

## Implementation order (one by one)

| Step | Story | Ship when |
|-----:|-------|-----------|
| 1 | US1 — Artefact-primary mid-workspace | Open workspace is calm and artefact-led, not equal widget clutter |
| 2 | US2 — Guided Phase journeys (1–7) | Shared engine drives real steps with soft-confirm; Phase 1 E2E + Phases 2–7 start |
| 3 | US3 — Skill invoke micro-flow | Curated skill runs ≥1 grounded step or refuses cleanly |
| 4 | US4 — First-class Unknowns resolve | Resolve/answer/dismiss without browser prompts; labels honest |
| 5 | US5 — Keyboard path + intentional motion | Situation → scope → artefact keyboard path; 2–3 purposeful motions |
| 6 | US6 — Human review kits | Brand + usability checklists runnable by humans; engineering cannot fake ≥4/5 |

Do **not** start the next story until the prior story’s acceptance scenarios pass and are recorded in `tasks.md` (when generated).

## Clarifications

### Session 2026-11-28 (defaults from 010 VERIFICATION)

- Q: Rewrite the whole Client chrome? → A: **No** — deepen 010 surfaces; keep `client/public/` ship path and grounding/MCP contracts.
- Q: Replace human SC-007/003/009 with agent-only? → A: **No** — package **review kits** so humans can close those criteria; agent prep does not count as ≥4/5 or ≥80% usability.
- Q: New deliverable types? → A: **No** — journeys/skills reuse existing GapAnalysis / explain / refuse matrix.
- Q: Invent per-phase second brains? → A: **No** — same conversation/grounding engine; journeys only sequence soft-confirm, evidence, generate, review.

## User Scenarios & Testing *(mandatory)*

### User Story 1 — Artefact-primary mid-workspace (Priority: P1)

After the user opens the workspace (Send or Open workspace), the main view feels **artefact- and conversation-led**: centre artefact/citations/split dominate attention; map, catalogue, journeys, and templates are secondary (collapsed, tabbed, or otherwise demoted) so the screen does not read as a dashboard of equal widgets. First paint from 010 remains brand + situation only.

**Why this priority**: 010 fixed first paint; VERIFICATION still flags FR-018 mid-chrome density as Partial — the daily working surface must match US17 spirit.

**Independent Test**: Open Client → Open workspace with no turn yet → visual/layout checklist: ≤1 primary content plane + demoted secondary chrome; map/catalogue not competing with empty artefact for equal weight.

**Acceptance Scenarios**:

1. **Given** first paint, **When** the user has not opened workspace, **Then** centre/right secondary panes remain hidden (010 behaviour preserved).
2. **Given** workspace open and no artefact yet, **When** the main view is inspected, **Then** conversation + empty artefact guidance are primary; map/catalogue/journeys/templates are secondary (not all fully expanded peer columns).
3. **Given** an artefact is open, **When** the main view is inspected, **Then** the artefact pane is the dominant centre focus; secondary tools do not overlay or equalize layout weight.
4. **Given** brand chrome ignored mid-session, **When** reviewers assess layout, **Then** specialised Lemo panes remain recognisable without reading as generic multi-widget chat.

---

### User Story 2 — Guided Phase journeys with soft-confirm (Priority: P1)

An operator starts a **Phase 1** journey and is walked through: situation → scope soft-confirm → optional evidence bind → orient/explain → GapAnalysis generate → review (split + unknowns). Advance only moves when the current step’s exit criteria are met (or the user explicitly skips with a clear label). Mid-exit returns to free chat with session state preserved. **Phases 2–7** appear in the catalogue and start the same engine with phase-appropriate step copy (not empty stubs).

**Why this priority**: 010 lists journeys but VERIFICATION marks FR-026/045 and SC-013/030 as shallow step counters — this is the biggest remaining operator-path gap.

**Independent Test**: Scripted Phase 1 journey completes situation → Accept scope → generate → review artefacts/split/unknowns; exit mid-journey → same session reloadable; start Phase 4 enters guided flow with visible step chrome.

**Acceptance Scenarios**:

1. **Given** a healthy Client, **When** the user starts Phase 1, **Then** a visible step indicator shows the current journey step and next action.
2. **Given** a journey on the scope step, **When** scope is only proposed, **Then** Advance does not silently treat scope as accepted; soft-confirm (Accept/Narrow/Broaden) is required or explicitly skipped with label.
3. **Given** scope accepted and situation present, **When** the user reaches generate, **Then** GapAnalysis can run with the same refuse/enable rules as free chat.
4. **Given** an active journey, **When** the user exits to chat, **Then** session, scope, and messages are preserved.
5. **Given** Phases 2–7 catalogue entries, **When** any is started, **Then** the Client enters the shared guided engine with phase-labelled steps (not a no-op).

---

### User Story 3 — Skill invoke as a grounded micro-flow (Priority: P1)

From skills discover, the user invokes a **curated grounded skill**. The Client runs at least one meaningful micro-flow step (e.g. propose scope from skill refs, draft situation prompt, or open related catalogue passage) using existing capabilities — **or** refuses with a clear reason when the skill is ungrounded/disabled. Invoke never invents framework doctrine or dumps only opaque metadata as “success.”

**Why this priority**: FR-043 / SC-028 remain Partial; skills are a core Lemo differentiator vs generic chat.

**Independent Test**: Invoke a known curated skill with framework refs → ≥1 visible next step or artefact/situation update; invoke unknown/disabled skill → refuse, no fake completion.

**Acceptance Scenarios**:

1. **Given** a curated skill with framework refs, **When** invoked from the Client, **Then** the user sees a concrete next step or session update derived from those refs (not metadata-only success).
2. **Given** an ungrounded or unknown skill id, **When** invoked, **Then** the Client refuses with an understandable reason and does not create framework claims.
3. **Given** a successful micro-flow step, **When** grounding applies, **Then** coverage/abstain rules from 010 still hold (no LLM override of abstain).

---

### User Story 4 — First-class Unknowns resolve UX (Priority: P2)

The Unknowns panel lets the user **answer** (user-provided note) or **dismiss** (with optional reason) inline in the workspace — without relying on a browser prompt dialog. Kind labels (`need-from-you` / `framework-cannot-answer`) stay visible. Debris filtering from 010 remains in force. Empty state is explicit.

**Why this priority**: FR-024 Partial — resolve via `prompt()` undermines the “explicit ignorance” panel.

**Independent Test**: Open unknown → fill note → mark user-provided → disappears from open list and appears as user-provided; dismiss with reason → not open; empty session shows empty copy only.

**Acceptance Scenarios**:

1. **Given** an open gap unknown, **When** the user submits an answer note in-panel, **Then** status becomes user-provided and the item leaves the open list.
2. **Given** an open abstain unknown, **When** the user dismisses with a reason, **Then** status is dismissed and the reason is stored for the session.
3. **Given** no open unknowns, **When** the panel is shown, **Then** it states that explicitly.
4. **Given** legacy debris unknowns, **When** the list is rendered, **Then** debris remains hidden (010 sanitize behaviour preserved).

---

### User Story 5 — Keyboard path and intentional motion (Priority: P2)

A keyboard-only operator can complete: focus situation → send → accept scope (when proposed) → open artefact/generate focus without requiring a pointer. Focus rings remain visible. The Client ships **at least two intentional motions** (e.g. workspace reveal, scope card appear, artefact open) that respect reduced-motion preferences.

**Why this priority**: FR-054/056 and SC-039 Partial — static a11y exists; path + motion do not.

**Independent Test**: Documented keyboard sequence succeeds on a healthy install; reduced-motion preference disables non-essential animation; checklist records 2–3 motions.

**Acceptance Scenarios**:

1. **Given** keyboard-only use, **When** the operator follows the documented primary path, **Then** they can send a situation, confirm scope if shown, and reach generate or artefact focus.
2. **Given** `prefers-reduced-motion`, **When** workspace opens or artefacts load, **Then** non-essential motion is disabled or minimized.
3. **Given** the design checklist, **When** reviewed, **Then** ≥2 intentional motions are named and purposeful (not decorative noise).

---

### User Story 6 — Packaged human brand and usability review kits (Priority: P3)

Engineering provides **printable/runnable review kits** so humans can execute SC-007 (brand ≥4/5), SC-003 (citations/coverage findability), and SC-009 (working-memory findability) without facilitator improvisation. Kits include scripts, pass/fail sheets, and links to the live Client. Completing the kits is a human gate — this story only makes them ready and tracked.

**Why this priority**: Marketing “full ship” still needs humans; VERIFICATION should not leave the path undefined.

**Independent Test**: Kit docs exist under assistant docs/specs; a dry-run agent or facilitator can walk the script; SPECS/VERIFICATION link the kits as the remaining human gates.

**Acceptance Scenarios**:

1. **Given** the brand kit, **When** five reviewers follow it with nav ignored, **Then** the sheet records identify-as-Lemo yes/no per reviewer (target ≥4/5).
2. **Given** the usability kit, **When** ≥5 target users follow it, **Then** the sheet records whether each can locate citations, coverage state, scope, and evidence binding without facilitator help.
3. **Given** kits are incomplete, **When** SPECS is updated, **Then** 010/011 still show human gates open — kits alone do not mark SC-007/003/009 Met.

---

### Edge Cases

- Journey Advance on refuse-only generate → show refuse, stay on step or move to review with refuse visible — never invent a deliverable.
- Skill invoke while scope unconfirmed → propose soft-confirm first or refuse with “confirm scope.”
- Unknown resolve with empty note → allow dismiss with reason required; user-provided requires non-empty note.
- Mega-scope from journey copy → same ≤3 dims / ≤2 phases cap and soft-confirm as free chat / map propose.
- Workspace density on narrow viewports → stack panes; do not drop Unknowns or coverage chrome permanently.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: Mid-workspace layout MUST keep artefact/conversation primary and demote map/catalogue/journeys/templates to secondary chrome after workspace open.
- **FR-002**: First-paint progressive disclosure from 010 MUST remain the default for new visits without stored workspace-open preference conflicts documented.
- **FR-003**: Phase 1 journey MUST sequence situation → scope soft-confirm → optional evidence → orient → generate → review using the shared Client engine.
- **FR-004**: Journey Advance MUST NOT silently accept proposed scope or expand mega-scope without soft-confirm or an explicit labelled skip.
- **FR-005**: Phases 2–7 MUST start the shared guided engine with phase-appropriate step labels.
- **FR-006**: Journey exit-to-chat MUST preserve session state (messages, scope, evidence binds).
- **FR-007**: Skill invoke MUST perform ≥1 grounded micro-flow step for curated skills or refuse with a clear reason.
- **FR-008**: Skill invoke MUST NOT invent framework claims or treat metadata dump as successful completion.
- **FR-009**: Unknowns resolve/dismiss MUST be completable in-panel without a blocking browser prompt dialog.
- **FR-010**: Unknowns MUST retain kind labels and 010 debris filtering behaviour.
- **FR-011**: A documented keyboard-only primary path MUST exist for situation → scope confirm → generate/artefact focus.
- **FR-012**: The Client MUST include ≥2 intentional motions and honour reduced-motion preferences.
- **FR-013**: Human brand and usability review kits MUST be published and linked from 010/011 verification docs.
- **FR-014**: This feature MUST NOT write to `framework/`, remove MCP stdio support, or weaken abstain/coverage honesty from prior features.
- **FR-015**: Scope caps and map `propose` soft-confirm from 010 MUST remain in force for journey and skill-driven scope changes.

### Key Entities

- **Journey run**: session-linked guided instance with phase id, current step, status (active/completed/exited), soft-confirm flags.
- **Journey step**: named stage with entry criteria, primary CTA, and exit criteria (including soft-confirm).
- **Skill micro-flow step**: grounded action derived from curated skill refs (prompt draft, scope propose, passage open, generate handoff).
- **Unknown resolution**: user-provided note or dismiss reason with status transition on an unknown item.
- **Human review kit**: script + score sheet for brand or usability criteria.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: In a layout checklist of 5 reviewers (or agent + 2 humans), **≥4/5** judge mid-workspace as artefact/conversation-primary rather than equal multi-widget dashboard after Open workspace.
- **SC-002**: Scripted Phase 1 journey completes situation → scope accept → generate → review on a healthy install in **100%** of automation fixtures; mid-exit preserves session in **100%** of fixtures.
- **SC-003**: Starting each of Phases 2–7 enters a guided flow with visible step chrome in **100%** of scripted starts.
- **SC-004**: Curated skill invoke produces ≥1 grounded micro-flow step in **100%** of positive fixtures; ungrounded invoke refuses in **100%** of negative fixtures.
- **SC-005**: Unknown resolve and dismiss succeed in-panel (no browser prompt) in **100%** of scripted UI/API fixtures; open list excludes debris in **100%** of fixtures.
- **SC-006**: Documented keyboard-only primary path completes without pointer in a recorded walkthrough (**pass/fail**).
- **SC-007**: Design checklist records ≥2 intentional motions; reduced-motion disables non-essential motion in a scripted check.
- **SC-008**: Brand and usability review kit documents exist and are linked; SPECS/VERIFICATION still mark SC-007/003/009 human gates open until humans run the kits.
- **SC-009**: MCP stdio smoke and Client abstain honesty regression suites remain green after ship (**100%** of existing smoke fixtures).
- **SC-010**: No journey/skill/map path accepts uncapped mega-scope without soft-confirm in **100%** of negative fixtures (≤3 dims / ≤2 phases proposal cap held).

## Assumptions

- `010` engineering ship surfaces remain the baseline; this feature deepens rather than replaces them.
- GapAnalysis remains the primary enabled deep deliverable; other types stay refuse-matrix driven.
- Human brand/usability numeric targets (e.g. ≥4/5) are unchanged from 010; 011 only packages the kits.
- Operators are EMs/leads/ICs on local Client; no multi-tenant auth or SaaS.
- AWP ships implementation; Speckit defines (no `/speckit-implement`).
- `008` US6 remote fetch remains deferred and out of scope here.

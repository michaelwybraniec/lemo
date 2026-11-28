# Feature Specification: Repo-grounded assessment

**Feature Branch**: `008-repo-grounded-assessment`  
**Created**: 2026-11-28  
**Status**: Draft — **plan complete** 2026-11-28; implement **one user story at a time** (P1 → P2 → P3)  
**Chronology**: Delivery Phase **7** (depends on `006`/`007` **shipped**)

**Input**: After rename/publish of Lemo, operators ask “assess this GitHub repo for today’s market.” Agents hit private-repo auth failures and Lemo only accepts a free-text situation — no local codebase grounding. Ship a bounded path: refuse bare remote URLs, accept a local repo path on gap analysis, add a curated skill + docs, keep market claims inside framework coverage, defer remote fetch.

**Design**: [`design-source/base.md`](./design-source/base.md) · [`plan.md`](./plan.md) · [`research.md`](./research.md) · [`contracts/repo-grounded-gap-analysis.md`](./contracts/repo-grounded-gap-analysis.md) · Program: [`../001-lemo-full-product/spec.md`](../001-lemo-full-product/spec.md)  
**UX**: [`../../docs/product-ux.md`](../../docs/product-ux.md) (§1 boundaries, §2 situation-first)

## Implementation order (one by one)

| Step | Story | Ship when |
|-----:|-------|-----------|
| 1 | US1 — Refuse bare remote repo URLs | Structured refuse + next step; no auth loops |
| 2 | US2 — Local `repo_path` on gap analysis | Gap analysis cites local evidence + framework sources |
| 3 | US3 — Curated codebase → dimensions skill | `skills_discover` ranks the new skill |
| 4 | US4 — Operator docs / README snippet | Copy-paste ask that works with US1–US2 |
| 5 | US5 — Market/adoption framing bounds | Abstain outside Dim 9 / Phase coverage |
| 6 | US6 — Optional authenticated remote fetch | **Deferred** until US1–US5 proven in use |

Do **not** start the next story until the prior story’s acceptance scenarios pass and are recorded in `tasks.md` (when generated).

## Clarifications

### Session 2026-11-28 (defaults)

- Q: Where may Lemo read a product codebase? → A: **Local absolute path only** in v1 (`repo_path`); must be an existing directory; no silent write into that tree or into `framework/`.
- Q: What happens if the user only shares a GitHub URL? → A: **Refuse** with a clear next step: clone/checkout locally and pass `repo_path` (or public mirror path).
- Q: Does “market adoption” become a new deliverable type? → A: **No** in this feature — stay on `gap_analysis`; market/adoption language only where framework Dimensions/Phases cover it; otherwise abstain/partial.
- Q: Remote private GitHub fetch? → A: **Out of scope for steps 1–5**; US6 only after demand.

## User Scenarios & Testing *(mandatory)*

### User Story 1 — Refuse bare remote repo URLs (Priority: P1)

An operator (or agent) asks Lemo to assess `https://github.com/…/repo` without a local path. Lemo refuses immediately with a structured reason and a short next step (provide a local checkout path). It does not attempt public API probes, invent repo contents, or loop on auth errors.

**Why this priority**: Stops the Forbidden/404 dance observed in real use; cheapest safety win before deeper grounding.

**Independent Test**: Call generate (or the documented entry tool) with a GitHub URL in the situation/options and no `repo_path` → refuse payload with next-step text; no deliverable file written.

**Acceptance Scenarios**:

1. **Given** situation or options contain a `github.com` (or equivalent host) URL and no usable `repo_path`, **When** gap analysis is requested, **Then** the response is a structured refuse (not a partial invented assessment).
2. **Given** that refuse, **When** the operator reads `message` / next step, **Then** it tells them to clone or open a local path and pass `repo_path`.
3. **Given** a refuse for a remote URL, **When** outputs INDEX is checked, **Then** no new export was appended for that attempt.

---

### User Story 2 — Local `repo_path` on gap analysis (Priority: P1)

An operator shares a local product checkout path and a market/engineering situation. Lemo generates a `gap_analysis` that combines (a) framework-grounded gaps/recommendations and (b) **evidence notes** drawn only from allowlisted reads under that path (e.g. README, package manifest, obvious config). Missing or non-directory paths refuse clearly.

**Why this priority**: Core product unlock — assessment about *their* product without remote auth.

**Independent Test**: Point `repo_path` at a fixture mini-repo with a README; generate `gap_analysis`; JSON validates; body references both framework sources and at least one local evidence path; fixture tree unchanged.

**Acceptance Scenarios**:

1. **Given** a valid local directory `repo_path` + situation, **When** `generate_deliverable(type=gap_analysis, …)` runs, **Then** a schema-valid GapAnalysisReport is produced with framework `sources` and local evidence cited (paths relative or clearly labelled as repo-local).
2. **Given** `repo_path` missing or not a directory, **When** generate runs with `repo_path` set, **Then** refuse with `repo_path_missing` / equivalent — no invented file tree.
3. **Given** a successful generate with `repo_path`, **When** the repo directory is inspected, **Then** Lemo created no new files there (read-only).
4. **Given** `repo_path` outside any configured allowlist (if allowlist is enabled), **When** generate runs, **Then** refuse rather than reading arbitrary paths.

---

### User Story 3 — Curated codebase → Phase 1 / Dimensions skill (Priority: P2)

An operator asks how to assess a codebase for readiness. `skills_discover` can rank a **curated** skill that maps “product/codebase current state” to Phase 1 (understand current state) and relevant Twelve Dimensions — with mandatory `framework_refs`. No fabricated skills from retrieval alone.

**Why this priority**: Guides agents to the right framework slice once US1–US2 exist.

**Independent Test**: Discover with situation “assess local product codebase for market readiness” → curated skill appears with Phase 1 / dimension refs; skill lacking refs is rejected at load time.

**Acceptance Scenarios**:

1. **Given** the curated skill is published, **When** `skills_discover` runs for a codebase-assessment situation, **Then** the skill is among ranked results with non-empty `framework_refs`.
2. **Given** a skill entry missing `framework_refs`, **When** catalogue load/validate runs, **Then** it is rejected (005 invariant preserved).

---

### User Story 4 — Operator docs for “share a repo” (Priority: P2)

README / install / MCP docs include a short, copy-paste example: local path + situation → `gap_analysis`, and what happens if only a URL is shared (refuse). Docs do not invent framework content.

**Why this priority**: Sets expectation so agents and humans stop pasting private URLs as the only input.

**Independent Test**: Docs contain the snippet; following it with US1–US2 behaviour matches the documented outcomes.

**Acceptance Scenarios**:

1. **Given** root or assistant README (and/or install MCP section), **When** an operator looks for “assess a repo”, **Then** they find a local-path example and a note that bare GitHub URLs are refused.
2. **Given** the documented example, **When** compared to US1–US2 acceptance, **Then** behaviour matches (no contradictory instructions).

---

### User Story 5 — Market / adoption framing bounds (Priority: P3)

When the situation emphasises “today’s markets” / adoption, gap analysis may use Business Alignment and related framework areas **only with sources**. Claims with no framework coverage are abstained or marked partial — never invented market research.

**Why this priority**: Prevents Lemo from becoming a generic market consultant; preserves §1 boundaries.

**Independent Test**: Situation heavy on “market trends” with thin product context → deliverable or refuse includes abstain/partial for uncovered market claims; framework-covered org/engineering gaps still appear when evidence exists.

**Acceptance Scenarios**:

1. **Given** a market-adoption situation with `repo_path`, **When** generate completes, **Then** recommendations that assert market facts without framework sources are absent or explicitly abstained.
2. **Given** framework coverage for current-state / alignment dimensions, **When** those apply to the situation, **Then** gaps/recommendations cite those framework paths.

---

### User Story 6 — Optional authenticated remote fetch (Priority: P3, deferred)

Later: with explicit operator consent and working credentials, fetch or mirror a private remote into a local workspace, then run US2. **Not scheduled** until steps 1–5 show real demand.

**Why this priority**: High cost / auth surface; local path already unblocks the workflow.

**Independent Test**: Deferred — tracked only; no acceptance required to close this feature’s MVP (US1–US4).

**Acceptance Scenarios**:

1. **Given** this feature’s MVP scope, **When** planning/tasks are written, **Then** US6 is labelled deferred and does not block ship of US1–US4.

---

### Edge Cases

- Situation mentions a URL **and** a valid `repo_path` → prefer local path; do not refuse solely because a URL was also mentioned.
- Empty repo directory → refuse or produce analysis with explicit “no local evidence” + framework-only grounding (no invented stack).
- Symlink `repo_path` escaping allowlist → treat as refuse (path safety).
- Very large trees → v1 may read only a small documented allowlist of filenames (README, package manifests, lockfiles, primary config); must not require full-repo embed.
- Confidential product details in local files → respect existing sensitivity / redaction rules from `007` on MCP output.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-008-001**: System MUST refuse gap-analysis requests that depend on a remote repository URL when no usable local `repo_path` is provided, with a structured refuse code and next-step message.
- **FR-008-002**: System MUST accept an optional local `repo_path` on gap-analysis generation and MUST verify it is an existing directory before reading.
- **FR-008-003**: System MUST treat the product repo as read-only (no writes under `repo_path` or `framework/`).
- **FR-008-004**: System MUST cite local evidence paths distinctly from framework sources in the deliverable (or attached provenance) when local files were used.
- **FR-008-005**: System MUST limit local reads to a documented small allowlist of entry files/patterns in v1 (not unbounded recursive ingest of the whole tree).
- **FR-008-006**: System MUST publish a curated skill for codebase/current-state assessment with mandatory `framework_refs` to Phase 1 and relevant dimension docs.
- **FR-008-007**: Operator-facing docs MUST include a local-path assessment example and MUST document URL refuse behaviour.
- **FR-008-008**: System MUST NOT invent market or competitive claims lacking framework grounding; uncovered asks MUST abstain or partial per existing grounding policy.
- **FR-008-009**: Authenticated remote repository fetch MUST remain out of MVP scope (US6 deferred).
- **FR-008-010**: Path allowlisting / refuse-outside-allowlist MUST be defined for v1 (default: require absolute path under user-configured roots or the explicit path the operator passed, with symlink escape refused).

### Key Entities

- **RepoPathOption**: Operator-supplied local directory used as read-only evidence root for gap analysis.
- **RemoteRepoRefuse**: Structured refuse when a remote URL is the only repo locator.
- **LocalEvidenceRef**: Provenance pointer to an allowlisted file under `repo_path`.
- **CodebaseAssessmentSkill**: Curated SkillEntry linking situations to Phase 1 / Dimensions framework refs.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: In a scripted dry-run, 100% of gap-analysis attempts with only a GitHub URL (no local path) return a structured refuse and write zero new exports.
- **SC-002**: With a fixture local repo, operators obtain a schema-valid gap analysis that includes ≥1 framework source and ≥1 local evidence citation in under one generate call.
- **SC-003**: `skills_discover` for a codebase-assessment situation returns the curated skill in the top results whenever the catalogue is loaded successfully.
- **SC-004**: A new operator can follow README/install docs alone to run the local-path flow without needing tribal knowledge about the old `one-front-framework` path.
- **SC-005**: Market-trend-only asks without framework coverage produce abstain/partial — not fabricated market research — in review of sample outputs (spot-check ≥3 fixtures).

## Assumptions

- Operators can clone or already have a local checkout; Lemo remains a local MCP assistant.
- v1 local evidence is “thin” (README + manifests + key config), not a full AST/code intelligence product.
- Existing `gap_analysis` schema remains the deliverable type; schema may gain optional fields for local evidence if needed without a new deliverable type.
- Framework coverage for “markets” is primarily via organisational/business-alignment and implementation phases — not external market datasets.
- GitHub host detection covers common `github.com` URL shapes; other forges may be treated similarly if they look like remote git hosting URLs.
- Allowlist defaults are conservative; expanding file patterns is a later change, not MVP.

## Dependencies

- **Requires:** `005` skills catalogue invariants; `006` gap_analysis generate/validate; `007` security/redaction/install docs patterns.
- **Unblocks:** Reliable “assess my product against Lemo” agent workflows without private-API thrash.

## Traceability

| Area | This feature |
|------|----------------|
| product-ux §1 scope / abstain | US5, FR-008-008 |
| product-ux §2 situation-first | US2 situation + optional repo_path |
| 005 curated skills | US3, FR-008-006 |
| 006 GapAnalysis E2E | US1–US2, US5 |
| 007 security / no framework write | FR-008-003 |

## Out of scope (MVP)

- Full-repo RAG ingest of arbitrary customer codebases into Chroma
- Writing PRs, tickets, or marketing plans into external systems
- New deliverable type `market_adoption`
- Guaranteed support for every git forge / monorepo layout
- US6 authenticated remote fetch

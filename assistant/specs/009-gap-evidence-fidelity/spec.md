# Feature Specification: Gap evidence fidelity

**Feature Branch**: `009-gap-evidence-fidelity`  
**Created**: 2026-11-28  
**Status**: Draft — **plan complete** 2026-11-28; implement **one user story at a time** (P1 → P3)  
**Chronology**: Delivery Phase **8** (depends on `008` **shipped**, including 8.7 synth)  
**Plan**: [`plan.md`](./plan.md) · [`research.md`](./research.md) · [`data-model.md`](./data-model.md) · [`contracts/gap-evidence-fidelity.md`](./contracts/gap-evidence-fidelity.md) · [`quickstart.md`](./quickstart.md)

**Input**: After 008 local `repo_path` grounding, real gap-analysis runs are schema-valid but misleading: thin root-only evidence, “Covered” mixes framework passage dumps with repo findings, missing Dockerfile is wrongly cited as Dimension 12, `framework` version shows unknown, and `in_scope_concepts` stays empty. Operators (and agents) treat the export as a readiness assessment when it is often a thin stub. Fix fidelity of evidence, dimension mapping, and export structure without inventing framework content or opening full-repo ingest.

**Design**: Builds on [`../008-repo-grounded-assessment/spec.md`](../008-repo-grounded-assessment/spec.md) · Program: [`../001-lemo-full-product/spec.md`](../001-lemo-full-product/spec.md)  
**UX**: [`../../docs/product-ux.md`](../../docs/product-ux.md) (§1 boundaries / abstain, §2 situation-first)

## Implementation order (one by one)

| Step | Story | Ship when |
|-----:|-------|-----------|
| 1 | US1 — Correct Dimension / packaging mapping | No Docker→Dim 12 false gaps; Dim 12 only for ops concepts the framework defines |
| 2 | US2 — Split repo-covered vs framework context | Export/readers can tell product evidence from retrieved passages |
| 3 | US3 — Deeper allowlisted local evidence | Monorepo / nested packaging docs surface without full-tree RAG |
| 4 | US4 — Framework version + in-scope concepts | Provenance fields populated when known |
| 5 | US5 — Applicability / out-of-scope for local-only products | Dim 12 / Phase 5 not forced as gaps when product is clearly non-prod |
| 6 | US6 — Operator docs for fidelity behaviour | Docs match new export shape and evidence depth |

Do **not** start the next story until the prior story’s acceptance scenarios pass and are recorded in `tasks.md` (when generated).

## Clarifications

### Session 2026-11-28 (defaults)

- Q: Full-repo recursive ingest into the vector store? → A: **No** — stay allowlisted; expand to documented shallow named paths (depth ≤ 2 for allowlisted basenames) and common packaging filenames.
- Q: New deliverable type? → A: **No** — remain on `gap_analysis`; optional structural fields / section labels only.
- Q: Should missing Docker ever become a gap? → A: **Only** if cited against packaging/runtime docs that the framework actually supports, **never** as Dimension 12 ownership/monitoring/severity. Prefer “not evidenced / out of scope” over false Dim 12 gaps.
- Q: User-reported ops facts in the situation? → A: **Out of this feature’s MVP** — agents may paste facts into situation text already; this feature fixes automated fidelity. Labelling user-reported vs repo-verified can be a later polish if needed.

## User Scenarios & Testing *(mandatory)*

### User Story 1 — Correct Dimension / packaging mapping (Priority: P1)

An operator runs gap analysis with local evidence that has no Dockerfile/compose. The deliverable does **not** claim a Dimension 12 gap solely because packaging files are missing. Dimension 12 language (ownership, monitoring, severity, recover) appears only when the situation or evidence speaks to those concepts — or the export abstains / marks unknown. Any packaging-related note cites only framework material that actually discusses runtime/deploy packaging, or is labelled as scan limitation / not framework-backed.

**Why this priority**: Current exports actively mis-teach the Twelve Dimensions; fixing mapping restores trust before deeper scans matter.

**Independent Test**: Fixture repo with README + package manifest, no Docker files → generate gap_analysis → no gap whose `framework_refs` include Dimension 12 solely for missing Docker/compose.

**Acceptance Scenarios**:

1. **Given** allowlisted evidence with no Dockerfile/compose, **When** gap analysis is generated, **Then** there is no gap that pairs “missing Docker/compose” with Dimension 12 framework refs.
2. **Given** a situation focused on Dimension 12 (ownership / monitoring / severity), **When** local evidence does not speak to those topics, **Then** the export abstains or marks those areas unknown/not evidenced — it does not invent Docker as a proxy finding.
3. **Given** packaging files are absent and no framework passage supports “Docker required for Dim 12”, **When** recommendations are listed, **Then** no recommendation asserts Dimension 12 closure via “add Dockerfile/compose” as if that were framework doctrine.

---

### User Story 2 — Split repo-covered vs framework context (Priority: P1)

An operator (or agent) reading the markdown/JSON export can tell **what the product repo evidenced** from **what the framework said in general**. Framework passages (maturity scorecard tables, phase intros, role blurbs) are not listed as “Covered” product findings. Covered product items cite local evidence paths. Framework material used for orientation lives in a clearly labelled context section (or equivalent structured fields).

**Why this priority**: Operators already misread framework dumps as “you have these practices”; section fidelity is as important as more files.

**Independent Test**: Generate against a fixture with only a README → export has ≥1 repo-covered item tied to that README path; scorecard/phase dump text is not under the repo-covered list.

**Acceptance Scenarios**:

1. **Given** a successful generate with local evidence, **When** the export is inspected, **Then** repo-backed covered items are visually/structurally distinct from framework context passages.
2. **Given** retrieval returns long framework excerpts, **When** those excerpts are included, **Then** they are labelled as framework context (not “covered in the product”).
3. **Given** no local evidence for a topic, **When** the framework still has related passages, **Then** the export does not present those passages as product coverage.

---

### User Story 3 — Deeper allowlisted local evidence (Priority: P1)

An operator points `repo_path` at a monorepo root (e.g. assistant + framework layout) or at a package subdirectory. Lemo’s allowlisted read finds more than a single root README when nested allowlisted files exist (e.g. package README, package manifest, compose/Dockerfile in documented locations within depth ≤ 2). Evidence remains read-only and bounded — not whole-tree embedding.

**Why this priority**: Real “Docker gap” false positives and empty engineering findings are often scan-depth artifacts; depth unlocks honest Dim 8 / packaging signals.

**Independent Test**: Fixture monorepo with root README advertising Compose and `assistant/docker-compose.yml` (or equivalent allowlisted nested path) → generate with root `repo_path` → local evidence includes the nested compose (or nested package README/manifest as applicable); no write under the fixture.

**Acceptance Scenarios**:

1. **Given** an allowlisted basename exists only under a first- or second-level subdirectory, **When** generate runs with `repo_path` at the repo root, **Then** that file can appear in local evidence (within the documented allowlist rules).
2. **Given** `repo_path` pointed at a package subdirectory that contains allowlisted files, **When** generate runs, **Then** evidence is collected from that subtree under the same allowlist rules.
3. **Given** a very large tree, **When** generate runs, **Then** Lemo still does not require unbounded recursive ingest; only documented allowlisted paths are read.
4. **Given** successful evidence collection, **When** the product tree is inspected, **Then** Lemo created no new files there.

---

### User Story 4 — Framework version and in-scope concepts (Priority: P2)

An operator reviewing a deliverable sees a real framework version (from the loaded framework package / manifest) rather than “unknown” when the framework is healthy. When search/explain identifies concepts in scope for the situation, `in_scope_concepts` (or equivalent) is non-empty for those concepts — not left blank by default after a healthy run.

**Why this priority**: Provenance gaps make exports look unfinished even when grounding_ok is true; cheap trust fix after mapping/structure.

**Independent Test**: Healthy framework + generate → report shows framework version matching the loaded framework; at least one in-scope concept when the situation clearly maps to Phase 1 or a named Dimension.

**Acceptance Scenarios**:

1. **Given** health reports framework reachable and a version is known to the runtime, **When** gap analysis completes, **Then** the deliverable’s framework version field is that known version (not `unknown`).
2. **Given** a situation that clearly names Phase 1 and/or Dimension 12, **When** generate completes with successful retrieval, **Then** in-scope concepts include entries reflecting that scope (or an explicit abstain reason if retrieval truly found none).

---

### User Story 5 — Applicability / out-of-scope for local-only products (Priority: P2)

When local evidence clearly describes a **local-only / non-production** tool (e.g. stdio MCP on a workstation) and the situation asks about Dimension 12 / Phase 5 operational readiness, the export may mark those areas **out of scope** or **not applicable** with a short reason — rather than emitting packaging gaps or implying production ops failures. This must stay evidence-tied (repo text or explicit situation), not a generic excuse to skip hard questions for production products.

**Why this priority**: Assessing Lemo-like products against Phase 5 produces noise; applicability labelling matches §1 abstain culture.

**Independent Test**: Fixture README stating local stdio / no production deployment + Dim 12-focused situation → export marks Dim 12 / Phase 5 N/A or out of scope with reason; no Docker→Dim 12 gap.

**Acceptance Scenarios**:

1. **Given** repo evidence (or situation) that the product is local-only / not production-hosted, **When** Dim 12 / Phase 5 is in the ask, **Then** the export marks applicability out of scope or N/A with a cited reason — not a false production-ops gap list.
2. **Given** evidence of a production service (deploy configs, prod runbooks in allowlisted files, or situation stating production), **When** Dim 12 is in scope, **Then** N/A must not be applied solely to avoid assessment; unknown/not evidenced remains allowed when files do not show ownership/monitoring.

---

### User Story 6 — Operator docs for fidelity behaviour (Priority: P3)

README / install / assessment docs briefly explain: (a) allowlisted evidence depth, (b) covered vs framework context, (c) that missing packaging ≠ Dimension 12, (d) local-only applicability. Docs do not invent framework content.

**Why this priority**: Stops agents from over-claiming assessments after the behaviour change.

**Independent Test**: Docs contain the fidelity notes; behaviour in US1–US5 matches what docs claim.

**Acceptance Scenarios**:

1. **Given** operator docs for repo-grounded gap analysis, **When** an operator looks for evidence limits and export shape, **Then** they find depth/allowlist, covered-vs-context, and Dim 12 mapping notes.
2. **Given** those docs, **When** compared to US1–US5 acceptance, **Then** instructions match shipped behaviour.

---

### Edge Cases

- Situation asks for “full Twelve Dimensions readiness” with thin evidence → partial/abstain with explicit scan limits; do not invent coverage.
- Nested allowlisted file is a symlink escaping `repo_path` → refuse that path (008 safety preserved).
- Both root and nested READMEs exist → cite both as distinct local evidence; do not merge into one false claim.
- Framework version unavailable (degraded health) → may show unknown **with** degraded provenance note; do not invent a version.
- User pastes ops facts only in situation text with empty allowlist hits → framework + situation grounding only; do not pretend facts were repo-verified (no new labelling MVP unless already cheap).

## Requirements *(mandatory)*

### Functional Requirements

- **FR-009-001**: System MUST NOT emit a Dimension 12 gap or recommendation whose sole local trigger is absence of Dockerfile/compose (or equivalent packaging filenames).
- **FR-009-002**: System MUST map Dimension 12 findings only to ownership, monitoring/observability, severity/escalation, recovery/DR, runbooks, or post-incident learning as defined by framework sources — or abstain / mark unknown when unsupported.
- **FR-009-003**: System MUST separate repo-backed covered findings from framework context passages in the gap_analysis export (markdown and structured body).
- **FR-009-004**: Repo-backed covered findings MUST cite at least one local evidence path when they claim product evidence.
- **FR-009-005**: System MUST extend allowlisted local reads to documented shallow named paths (depth ≤ 2 for allowlisted basenames), including common packaging filenames, without full-repo ingest.
- **FR-009-006**: System MUST remain read-only under `repo_path` and `framework/` (008 invariant).
- **FR-009-007**: When the runtime knows the loaded framework version, gap_analysis MUST report that version (not `unknown`).
- **FR-009-008**: When situation + retrieval identify Phase/Dimension scope, system MUST populate in-scope concepts accordingly, or record an explicit empty/abstain reason.
- **FR-009-009**: System MUST support marking Dimension 12 / Phase 5 as out of scope or N/A when evidence or situation clearly indicates a local-only / non-production product.
- **FR-009-010**: Operator docs MUST describe evidence depth, export section meaning, Dim 12 mapping rules, and local-only applicability.
- **FR-009-011**: System MUST NOT invent framework practices, market claims, or deliverable types; uncovered asks remain abstain/partial.

### Key Entities

- **RepoCoveredItem**: Product finding supported by one or more local evidence paths.
- **FrameworkContextItem**: Retrieved framework passage used for orientation, not product coverage.
- **ApplicabilityMark**: In-scope / unknown / out-of-scope (N/A) for a Dimension or Phase relative to the product.
- **AllowlistedEvidencePath**: Relative path under `repo_path` matching the documented shallow allowlist.
- **DimensionMappingRule**: Binding between local signals and framework refs that forbids Docker→Dim 12.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: In a fixture spot-check (≥3 repos without Docker files), 0% of gap exports cite Dimension 12 solely for missing packaging files.
- **SC-002**: In a fixture spot-check (≥3 generates), reviewers can identify repo-covered vs framework-context sections in under 30 seconds without reading the generator code.
- **SC-003**: On a documented monorepo fixture with nested allowlisted packaging or package README, ≥1 nested local evidence path appears in the export after a single generate.
- **SC-004**: On healthy framework runs, 100% of sample gap exports (≥5) show a concrete framework version string (not `unknown`).
- **SC-005**: For a local-only product fixture + Dim 12 situation, the export marks Dim 12 / Phase 5 N/A or out of scope rather than listing packaging-as-Dim-12 gaps — in 100% of scripted runs of that fixture.
- **SC-006**: A new operator can explain evidence limits and Dim 12 mapping from docs alone in a dry-run Q&A (pass/fail checklist).

## Assumptions

- `008` refuse-URL, `repo_path`, curated codebase skill, and thin-scan security model remain the base; this feature refines fidelity, not the delivery type.
- Allowlist expansion stays conservative (named basenames, depth ≤ 2); AST/code-intel and Chroma ingest of customer trees stay out of scope.
- Framework Dimension 12 / Phase 5 Markdown already defines ops maturity; packaging may appear elsewhere or not at all — generators must follow sources, not invent Docker doctrine.
- Assessing the Lemo monorepo itself is a valid test case but not the only customer shape (JS apps, Python packages, etc. still matter).
- Agents continue to call `skills_discover` then `generate_deliverable`; no new MCP tool is required for MVP.

## Dependencies

- **Requires:** `008` local evidence + synth path; `006` gap_analysis schema/generate/validate; healthy framework load for version reporting.
- **Unblocks:** Trustworthy “assess my checkout” agent sessions that do not mis-label Dimensions or over-claim coverage.

## Traceability

| Area | This feature |
|------|----------------|
| product-ux §1 scope / abstain | US1, US5, FR-009-002, FR-009-009, FR-009-011 |
| product-ux §2 situation-first | US2–US4 situation + evidence shaping export |
| 008 thin allowlist | US3, FR-009-005 (expand, do not remove bounds) |
| 008 Dim mapping / 8.7 synth | US1, FR-009-001–002 |
| 006 GapAnalysis E2E | US1–US5 |

## Out of scope (MVP)

- Full-repo RAG / embedding of arbitrary customer code
- New deliverable types
- Authenticated remote fetch (008 US6)
- Mandatory structured “user-reported vs repo-verified” labelling of free-text situation facts
- Guaranteeing complete Twelve Dimensions coverage from allowlisted files alone
- Changing Claude/Cursor permission UI icons or other client chrome

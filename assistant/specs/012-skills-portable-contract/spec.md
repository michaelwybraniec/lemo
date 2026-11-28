# Feature Specification: Skills portable contract

**Feature Branch**: `012-skills-portable-contract`  
**Created**: 2026-11-28  
**Status**: Draft — **tasks complete** 2026-11-28; next AWP `12.0` / US1  
**Chronology**: Delivery Phase **11** (after `011` define; may ship schema/export in parallel with `011` Client UX; prefer contract data before or with `011` US3)  
**Input**: Make the Spec → Skill → Tools contract explicit so the same curated skill runs in three modes — **with MCP**, **without tools** (checklist + framework citations), and **symbiosis** (skill owns procedure + eval; MCP owns grounded retrieval + validated outputs). Dual-package skills as Anthropic Agent Skills folders (`SKILL.md` + `reference/` + optional `scripts/` / evaluations), following the [MCP Builder](https://www.claudeskills.org/docs/skills-cases/mcp-builder) pattern for packaging and MCP evolution. Keep skills non-MCP primitives (no `run_skill` mega-tool). Upgrade the Domain ship set; add User Spec, GapAnalysis compose, and Lemo-adapted MCP Builder skills. Trajectory + read-only MCP evals. Do not invent framework content; do not write Speckit/AWP output into `framework/` (constitution).

**Depends on**: [`../005-catalogue-skills/spec.md`](../005-catalogue-skills/spec.md) · [`../006-capabilities-deliverables/spec.md`](../006-capabilities-deliverables/spec.md) · feeds [`../011-client-workspace-depth/spec.md`](../011-client-workspace-depth/spec.md) US3  
**Design**: Program [`../001-lemo-full-product/spec.md`](../001-lemo-full-product/spec.md) · `assistant/base.md` §7 / §10 · framework Part III §7 / Part IV §9.3a (read-only cite)  
**Constitution**: Assistant-scoped delivery; framework authority; MCP as inbound adapter only; Speckit defines / AWP ships

## Implementation order (one by one)

| Step | Story | Ship when |
|-----:|-------|-----------|
| 1 | US1 — Spec → Skill → Tools contract documented | Operators and harness authors can state the three modes without reading code |
| 2 | US2 — Skill entry contract fields + validation | Curated skills declare User Spec slice, tool policy, success, recovery; empty required tools ⇒ offline-valid |
| 3 | US3 — Domain ship-set upgrade + spine additions | Existing four skills meet quality bar; User Spec, Gap compose, MCP-Builder-Lemo skills curated |
| 4 | US4 — Anthropic dual packaging (SKILL folders) | Same skill exportable as Agent Skills layout; usable without Lemo server |
| 5 | US5 — Trajectory + MCP Builder–style evals | Discover/order/tool-policy and read-only MCP Qs gate regressions |
| 6 | US6 — Handoff for Client invoke (`011` US3) | Tool policy + steps consumable by Client without inventing a run_skill tool |

Do **not** start the next story until the prior story’s acceptance scenarios pass and are recorded in `tasks.md` (when generated).

## Clarifications

### Session 2026-11-28 (plan defaults)

- Q: Turn each skill into an MCP tool? → A: **No** — skills stay curated playbooks; MCP remains discover / browse / search / explain / generate / validate / diagnostics.
- Q: Where do doctrine updates live? → A: **Assistant docs** (`skills-catalogue.md`, ADR, capability docs) that cite framework §7 / §9.3a — **no writes into `framework/`**.
- Q: Export layout? → A: Anthropic-style folders under assistant-owned catalogue path: `SKILL.md` + `reference/` (+ optional scripts/evaluations).
- Q: Scope vs `011`? → A: **012 owns contract, data, export, eval**; **011 US3 owns Client invoke UX** consuming those fields.
- Q: MCP Builder role? → A: Packaging + eval pattern for all Lemo skills; plus one Domain skill that adapts MCP Builder’s four phases to changing **Lemo’s** MCP surface.

## User Scenarios & Testing *(mandatory)*

### User Story 1 — Three-mode contract is explicit (Priority: P1)

An operator or harness author reads Lemo skills docs and understands: (1) User Spec is the delivery contract; (2) a skill is a portable playbook that slices that contract; (3) tools/MCP are optional adapters; (4) the same skill can run **with MCP**, **without tools**, or in **symbiosis**. They see that skills are not MCP primitives and that inventing skills or framework claims is forbidden.

**Why this priority**: Without a written contract, packaging and Client invoke diverge; Anthropic “specs > agents” intent is lost.

**Independent Test**: Review published assistant skills docs + ADR; a checklist confirms three modes, Spec→Skill→Tools, and “no run_skill mega-tool” are stated.

**Acceptance Scenarios**:

1. **Given** the skills catalogue docs, **When** a reader looks for how to run a skill offline, **Then** the no-tools checklist path is documented as first-class (not a degraded footnote).
2. **Given** the same docs, **When** a reader looks for MCP usage, **Then** discover → follow skill steps → optional listed tools is described (symbiosis).
3. **Given** the ADR/docs, **When** checked for MCP design, **Then** skills are explicitly not MCP tools and existing tool list remains the access surface.

---

### User Story 2 — Skill entries declare contract fields (Priority: P1)

A maintainer adds or updates a curated skill. The skill must declare: which User Spec slice it implements; required / optional / forbidden tools (required may be empty); success criteria for **outcome** and **trajectory**; recovery guidance; and numbered steps. Validation rejects skills that lack framework refs, evidence-only discipline, or (for the ship set) empty steps. Skills with empty required tools remain valid for offline use.

**Why this priority**: Schema is the enforceable Spec→Skill→Tools contract.

**Independent Test**: Load catalogue fixtures — valid offline skill passes; missing refs / evidence_only false / ship-set without steps fails; discover returns new fields without fabricating ids.

**Acceptance Scenarios**:

1. **Given** a curated skill with empty required tools and complete steps/refs, **When** validated, **Then** it is accepted as offline-valid.
2. **Given** a skill missing framework refs or with evidence_only not true, **When** validated, **Then** it is rejected.
3. **Given** a ship-set skill with empty steps, **When** validated for ship quality, **Then** it is rejected or flagged unfit to ship.
4. **Given** `skills_discover`, **When** a situation matches, **Then** returned entries include tool policy and success fields when present — still only curated ids.

---

### User Story 3 — Domain ship set upgraded and extended (Priority: P1)

Operators get a small Domain set on the Agentic SDLC spine: the four existing skills upgraded to the quality bar, plus User Spec write/refine, GapAnalysis compose, and a Lemo-adapted MCP Builder skill (research → implement → review → eval for Lemo MCP changes). Each skill is runnable as numbered steps with framework citations alone.

**Why this priority**: Thin stubs make three-mode and Client invoke theatre.

**Independent Test**: For each ship-set skill, walk steps offline using only cited framework paths; optional tool lists only name existing Lemo capabilities.

**Acceptance Scenarios**:

1. **Given** each of the four upgraded skills, **When** followed offline, **Then** steps + citations produce a usable scope or checklist without calling tools.
2. **Given** the User Spec skill, **When** followed, **Then** it points at the User Spec template / Part III §7 done-bar intent without inventing new doctrine.
3. **Given** the GapAnalysis compose skill, **When** tools are unavailable, **Then** steps still scope the ask; when tools are available, optional generate/validate are listed — not required for understanding.
4. **Given** the MCP-Builder-Lemo skill, **When** followed, **Then** it adapts the four MCP Builder phases to Lemo (hex ports, no framework invention, eval as deliverable) and remains offline-valid.

---

### User Story 4 — Dual packaging as Anthropic Agent Skills (Priority: P1)

A team without the Lemo server exports or opens a skill folder (`SKILL.md` + `reference/` + optional scripts/evaluations) compiled from the stable curated skill spec. The body matches the catalogue entry intent. Progressive loading stays thin: name/purpose first; references on demand. Maintainers do not hand-maintain a divergent second copy in chat.

**Why this priority**: Portability across Claude / Cursor / Codex is the Anthropic-aligned deliverable.

**Independent Test**: Compile or open one ship-set skill folder; compare purpose/steps/tool policy to catalogue; run offline checklist from `SKILL.md` alone.

**Acceptance Scenarios**:

1. **Given** a curated skill spec, **When** exported, **Then** an Anthropic-shaped folder exists with a thin `SKILL.md` and supporting `reference/` as needed.
2. **Given** the export and the catalogue entry, **When** compared, **Then** purpose, steps, tool policy, and framework refs align (no ad-hoc rewrite).
3. **Given** only the export folder (no Lemo server), **When** an agent or human follows `SKILL.md`, **Then** they can complete the offline path.

---

### User Story 5 — Trajectory and MCP Builder–style evaluations (Priority: P2)

Maintainers run a small eval suite: situations map to expected skill id(s) and tool policy; offline path still yields grounded scope; negative cases (fabricated skill ids, skipped refs) fail. Separately, read-only, independent, verifiable questions exercise Lemo MCP capabilities the way MCP Builder recommends for server quality — without destructive writes to framework authority.

**Why this priority**: Specs and skills must survive harness churn; eval proves trajectory not brand-of-agent.

**Independent Test**: Ship-gate fixtures: positive discover/trajectory cases pass; negatives fail; MCP read-only Qs have stable expected answers.

**Acceptance Scenarios**:

1. **Given** a fixture situation for codebase current-state, **When** discover/trajectory is evaluated, **Then** the expected curated skill id and empty-or-optional tool policy match.
2. **Given** a fabricated skill id, **When** evaluated, **Then** the case fails closed (no invent).
3. **Given** the MCP read-only eval set, **When** run against a healthy Lemo server, **Then** verifiable answers match fixtures without mutating `framework/`.

---

### User Story 6 — Handoff for Client skill invoke (Priority: P2)

Client / `011` US3 authors can consume skill steps and tool policy: invoke runs ≥1 grounded micro-flow using existing capabilities, or refuses when required tools are missing or refs are insufficient. This feature does not build Client UI; it documents and exposes the contract fields Client must honor.

**Why this priority**: Prevents Client inventing parallel skill semantics.

**Independent Test**: Contract/docs list fields Client must read; a fixture skill with a missing required tool documents refuse expectation; empty required tools document offline/micro-flow-without-tools expectation.

**Acceptance Scenarios**:

1. **Given** the handoff note, **When** `011` US3 is implemented, **Then** implementers know which skill fields drive invoke vs refuse.
2. **Given** a skill with a non-empty required tool that is unavailable, **When** invoke policy is applied, **Then** refuse (or degrade only if docs explicitly allow) — never invent.
3. **Given** a skill with empty required tools, **When** invoke policy is applied, **Then** checklist/micro-flow steps remain allowed without MCP tools.

---

### Edge Cases

- Skill lists an optional tool that does not exist in the capability matrix → validation or docs refuse that optional name; do not invent tools.
- Export drift (catalogue edited, export stale) → CI or documented regenerate step catches mismatch.
- Discover ranks a skill whose steps are incomplete → ship-set gate fails before release; discover still must not fabricate.
- User asks for general MCP advice outside framework + Lemo surface → abstain / point only to curated MCP-Builder-Lemo skill + cited sources.
- Concurrent `011` Client invoke before 012 schema lands → Client may keep metadata-thin invoke only until fields exist; SPECS notes dependency.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: Assistant skills documentation MUST describe the Spec → Skill → Tools layering and the three run modes (MCP / no-tools / symbiosis) as first-class.
- **FR-002**: Skills MUST remain non-MCP primitives; the product MUST NOT add a generic `run_skill` (or equivalent) MCP tool that replaces playbooks.
- **FR-003**: Every curated skill MUST continue to require framework refs and evidence-only discipline from `005`.
- **FR-004**: Curated skills MUST declare User Spec slice intent, required/optional/forbidden tools, success outcome, success trajectory, recovery, and numbered steps for the Domain ship set.
- **FR-005**: Empty `required_tools` MUST mean the skill is valid for the no-tools path.
- **FR-006**: `skills_discover` MUST return only curated skills and MUST surface contract fields when present without inventing skills.
- **FR-007**: The Domain ship set MUST include upgraded existing skills plus User Spec, GapAnalysis compose, and Lemo-adapted MCP Builder skills, each offline-runnable via steps + citations.
- **FR-008**: The product MUST dual-package ship-set skills as Anthropic Agent Skills–shaped folders compiled from the stable curated spec (not ad-hoc chat copies).
- **FR-009**: MCP evolution guidance for Lemo MUST follow MCP Builder phases (research → implement → review → eval) without writing into `framework/` or weakening hex adapter boundaries.
- **FR-010**: Evaluation MUST cover skill trajectory (selection, order, tool policy) and a small read-only MCP verifiable question set.
- **FR-011**: This feature MUST document handoff fields and refuse rules for Client skill invoke (`011` US3) without implementing Client UI here.
- **FR-012**: This feature MUST NOT invent framework doctrine, MUST NOT write Speckit/AWP/export SoT into `framework/`, and MUST NOT remove MCP stdio or weaken abstain/grounding rules from prior features.
- **FR-013**: Optional/required tool names on skills MUST reference existing Lemo capabilities only (or be rejected).

### Key Entities

- **Skill contract entry**: curated playbook with situations, framework refs, User Spec slice, tool policy, steps, success (outcome + trajectory), recovery, evidence-only flag.
- **Run mode**: MCP | no-tools | symbiosis — how a consumer executes the same skill.
- **Skill export package**: Anthropic-shaped folder (`SKILL.md`, `reference/`, optional scripts/evaluations) derived from the contract entry.
- **Trajectory eval case**: situation → expected skill id(s) and tool policy (+ negative fabricate cases).
- **MCP read-only eval case**: independent verifiable question/answer pair exercising Lemo tools without destructive framework writes.
- **Client invoke handoff**: documented mapping from contract fields to allow/refuse micro-flow behaviour.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: A reader checklist of 5 items (three modes, Spec→Skill→Tools, offline first-class, skills ≠ MCP tools, symbiosis) is fully satisfied by published assistant docs in **100%** of reviewer passes (≥2 reviewers or agent + 1 human).
- **SC-002**: **100%** of Domain ship-set skills validate with framework refs, evidence-only, non-empty steps, and declared tool policy; skills with empty required tools pass an offline walkthrough fixture.
- **SC-003**: `skills_discover` returns ⊆ curated set in **100%** of fixtures and never invents skill ids.
- **SC-004**: **100%** of ship-set skills have an Anthropic-shaped export whose purpose/steps/tool policy match the curated spec (automated or checklist drift check).
- **SC-005**: Trajectory fixtures: positive cases pass and fabricate-id negatives fail in **100%** of ship-gate runs.
- **SC-006**: MCP read-only eval set (≥5 stable Qs) matches expected answers on a healthy server in **100%** of CI fixtures without modifying `framework/`.
- **SC-007**: Client invoke handoff doc lists required fields and refuse rules; `011` US3 can cite it without inventing parallel skill semantics (**pass/fail** link check).
- **SC-008**: Existing MCP smoke + grounding/abstain regression suites remain green after ship (**100%** of prior smoke fixtures).

## Assumptions

- Target consumers: EM/lead/IC operators, Claude Desktop via Lemo MCP, and Cursor/Claude/Codex via exported skill folders.
- Anthropic MCP Builder is a **pattern and process reference** (and one adapted Domain skill), not a requirement to vendor upstream skill files into `framework/`.
- GapAnalysis remains the primary deep deliverable; compose skill orchestrates existing generate/validate optionally.
- Workflow entity remains deferred (`005`); optional steps on skills suffice.
- Graduation Domain → Core → Always-on remains manual/process; this feature ships Domain quality only.
- `011` may proceed on US1–US2 without 012; US3 should consume 012 contract fields when available.
- AWP ships implementation; Speckit defines (no `/speckit-implement`).
- Constitution path rules: all new artifacts under `assistant/`; cite framework Markdown read-only.

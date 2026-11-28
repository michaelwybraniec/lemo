# Feature Specification: Lemo Full Product (Program Index)

**Feature Branch**: `001-lemo-full-product`

**Created**: 2026-11-27

**Status**: Program orchestration **excellent / complete** (2026-11-27) — full FRs; delivery via `002`–`007`

**Chronology**: See [`../SPECS.md`](../SPECS.md). Delivery is sequenced as features `002`→`007` (Phases 1–6). This `001` keeps **full product context** so nothing in `base.md` is lost when working phase-by-phase.

**Input**: User description: Build the full Lemo product from `assistant/base.md` with no optimization, no invented assumptions that change meaning, and no shortening of decided requirements. Speckit project root is `assistant/`.

**Authoritative design source (verbatim, complete)**:
[`design-source/base.md`](./design-source/base.md) → shared [`../_shared/design-source/base.md`](../_shared/design-source/base.md) ≡ `assistant/base.md`

That file is the complete design discussion, decisions, open questions, and delivery guardrails. **This `spec.md` must not reduce, replace, or override decided requirements in that source.** Where this template-structured summary and the design source differ on decided content, **the design source wins**. Open questions in the design source remain open until explicitly resolved (except the three clarifications already recorded below). Phase specs `002`–`007` **sequence** work; they do **not** cancel requirements owned by other phases.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Describe a situation and get framework-grounded guidance (Priority: P1)

A person (developer, QA, product, lead, manager, CEO, or other) describes a problem, goal, or situation in ordinary language, without selecting a job title. Lemo interprets the situation, identifies likely framework domains, practices and skills, suggests a relevant scope, explains why, asks the user to confirm or refine, and adapts depth of explanation to the task and audience. Answers for framework-specific topics are grounded only in the framework: covered with sources, partially covered with gaps named, or not covered with abstention (no invented framework position).

**Why this priority**: Core value of Lemo — knowledge access and application of the framework from natural language.

**Independent Test**: With a local framework copy available read-only, a user can describe a situation and receive a scoped, evidence-linked response (or a clear abstention) without choosing a role.

**Acceptance Scenarios**:

1. **Given** a local framework installation and Lemo running for the primary conversational client, **When** the user describes a situation in ordinary language, **Then** Lemo proposes a relevant framework scope with rationale and invites confirm/refine.
2. **Given** a question explicitly covered by the framework, **When** the user asks it, **Then** Lemo answers from the framework and provides source references.
3. **Given** a question only partially covered, **When** the user asks it, **Then** Lemo states what the framework says and what it does not specify.
4. **Given** a question not covered by the framework, **When** the user asks it (including an explicit request for general advice), **Then** Lemo abstains: states that the framework does not cover it and does not supply general-knowledge guidance or invent a framework position.
5. **Given** a user who never selects a job title, **When** they complete the above flows, **Then** the flows still work.

---

### User Story 2 - Discover, navigate, and explain framework knowledge (Priority: P1)

Users and agents start from a concept or situation and find relevant material and related concepts via a framework knowledge catalogue (overview, domains, practices, processes, skills, roles, maturity criteria if defined, outcomes, glossary, relationships, versions/provenance). Relationships that are derived are labelled inferred and not presented as official framework statements unless validated.

**Why this priority**: Required for trustworthy navigation and for all later application capabilities.

**Independent Test**: User or agent can locate a practice/concept, see provenance (source path/heading/passage), and explore related concepts with explicit vs inferred labelling.

**Acceptance Scenarios**:

1. **Given** indexed framework content, **When** the user searches or browses for a practice or concept, **Then** Lemo retrieves relevant material with source provenance preserved.
2. **Given** an inferred relationship, **When** it is shown, **Then** it is labelled as inferred and not as an official framework statement unless validated.
3. **Given** official vs locally modified vs locally added content, **When** content is retrieved or cited, **Then** Lemo distinguishes those cases and does not attribute local guidance to the official framework.

---

### User Story 3 - Discover and use framework skills (Priority: P2)

Users discover skills (reusable ways of applying framework knowledge, distinct from knowledge and from workflows) from a problem description. Skills are documented for people and agents, grounded in framework references, and do not introduce unsupported engineering requirements. Skill-like packages may be exposed through documented instructions, prompts, resources and workflows compatible with the client (MCP has no universal portable “skill” primitive).

**Why this priority**: Design requires a discoverable skills catalogue connected to knowledge and navigation; exact skill model depends on framework inspection (open questions in design source §7).

**Independent Test**: From a problem description, user can see suggested skills with purpose, applicability, and framework references, without unsupported practices being introduced.

**Acceptance Scenarios**:

1. **Given** skills documented for the product, **When** the user describes a problem, **Then** Lemo suggests relevant skills and related framework areas for confirm/refine.
2. **Given** a skill entry, **When** it is shown or invoked via the agreed exposure form, **Then** it includes grounding to framework references and does not add unsupported requirements.

---

### User Story 4 - Apply the framework (assess, gaps, recommend, plan) (Priority: P2)

Lemo helps apply the framework to real engineering and organisational situations: maturity assessment if criteria exist, gap analysis, framework-grounded recommendations, improvement roadmaps/action plans, RACI/responsibility views only where evidence exists, operating-model and process/SDLC descriptions, executive summaries, agentic-adoption exploration — always subject to what the framework actually supports. Lemo generates deliverables; it does not maintain or update external backlogs or project-management systems.

**Why this priority**: Application value beyond search is a core product goal; several capabilities remain contingent on framework evidence (open questions in design source §8).

**Independent Test**: For a supported capability, user can produce a grounded deliverable; for unsupported capability, Lemo reports insufficient framework evidence rather than inventing criteria.

**Acceptance Scenarios**:

1. **Given** framework-supported assessment criteria and user-supplied evidence, **When** the user requests an assessment, **Then** Lemo produces a grounded assessment with sources.
2. **Given** insufficient framework criteria for a requested RACI or assessment, **When** the user requests it, **Then** Lemo reports that the framework does not provide enough information rather than inventing it.
3. **Given** a generated improvement plan, **When** the user reviews it, **Then** it is an exportable deliverable and Lemo has not updated any external project-management system.

---

### User Story 5 - Generate multi-format deliverables for people and agents (Priority: P2)

The same structured result can be rendered for humans (e.g. Markdown, Mermaid, tables/charts, Gantt/roadmap views, CSV, SVG/PDF as selected) and machines (JSON with documented schemas as leading canonical option; YAML optional). Deliverables carry identifiers, evidence, framework references, provenance, version information, and sensitivity as required by the design. Planning formats are not forced to a single methodology (backlog ≠ waterfall ≠ Gantt visualisation). Other agents consume via MCP and/or exported files.

**Why this priority**: Explicit product goal for dual human/agent consumption.

**Independent Test**: One structured result yields consistent human and machine representations; exports are discoverable under configured output locations outside the original framework tree.

**Acceptance Scenarios**:

1. **Given** a generated deliverable, **When** exported as machine-readable and human-readable forms, **Then** meaning is preserved across representations.
2. **Given** configured output location, **When** files are saved, **Then** they are not written into the original framework source tree.
3. **Given** another agent, **When** it consumes MCP resources/tools and/or exported files with schemas, **Then** it can discover capabilities and outputs as documented.

---

### User Story 6 - Operate Lemo locally with Claude Desktop via MCP (Priority: P1)

Primary conversational client is Claude Desktop connected to a local MCP server over stdio (no public endpoint required for that primary path). MCP exposes tools, resources/resource templates, and prompts aligned with implemented capabilities; business logic does not depend on Claude or MCP. Users install locally; framework Markdown remains source of truth; data, indexes, config, logs, and outputs persist outside a replaceable runtime container when Docker packaging is used. Platforms targeted: Windows, macOS, Linux.

**Why this priority**: Agreed primary integration and local-first packaging direction.

**Independent Test**: Claude Desktop (or MCP inspector) can invoke Lemo tools/resources over local stdio; framework files remain unmodified by Lemo writes.

**Acceptance Scenarios**:

1. **Given** Lemo MCP server configured for Claude Desktop, **When** the client launches the local server over stdio, **Then** implemented tools/resources/prompts are callable.
2. **Given** normal operation, **When** Lemo reads framework content, **Then** the framework directory is treated as read-only by default and outputs go to separate configured locations.
3. **Given** a user, **When** they view product messaging about locality, **Then** it is clear that Claude’s model may process prompts and retrieved passages in Anthropic’s cloud even when MCP/data stay local.
4. **Given** an environment where Docker is unavailable or blocked, **When** the user follows non-Docker install docs, **Then** they can run the local MCP server through the supported non-Docker runtime.

---

### User Story 7 - Diagnostics, customisation visibility, security, and quality (Priority: P3)

Operators get local health checks, diagnostic reports, logs (without unnecessary sensitive content), and visibility into application vs framework versions and local modifications. Security follows least privilege and allowlisted directories; confidential assessment data is separated from reusable framework knowledge. Quality assurance covers retrieval, grounding, abstention, deliverable validity, and regression — including negative tests for inventing framework advice.

**Why this priority**: Required for production operation; builds on core capabilities.

**Independent Test**: Health/diagnostic report distinguishes healthy customisation from error; a known out-of-framework question fails closed (abstain) in evaluation.

**Acceptance Scenarios**:

1. **Given** a running installation, **When** health/diagnostics run, **Then** they report MCP/config/index/framework/application status and local modification visibility without treating all local mods as errors.
2. **Given** confidential assessment content, **When** logging and MCP resource exposure occur, **Then** sensitive content is not unnecessarily logged or broadly exposed.
3. **Given** the evaluation set includes an uncovered question, **When** tests run, **Then** abstention (not invented framework guidance) is verified.

---

### Edge Cases

- Situation spans several framework domains (design open question 2.5).
- Conflicting or ambiguous framework statements (5.2).
- User explicitly asks for general advice outside the framework (5.5–5.6) — **resolved: always abstain**; no general-knowledge fill-in.
- Missing team information for assessment/roadmap (8.7).
- Framework lacks maturity/RACI criteria (8.2, 8.6).
- Local modifications, renames, deletions, merge conflicts on framework update (13.x).
- Docker unavailable or blocked (14.9) — **resolved: first-class non-Docker local runtime** alongside preferred Docker/Compose path.
- Mixed explicit/implicit framework relationships — Phase 1 must document both; inferred links labelled.
- Index loss/incompatibility requiring rebuild (12.5).
- Dates/effort/priority not supplied by user (9.7).

## Requirements *(mandatory)*

### Functional Requirements

Requirements below restate **decided** product obligations from the design source. They do not invent answers to open questions. Open items are listed under “Open questions carried forward.”

- **FR-001**: Lemo MUST help users understand and apply the existing written framework for IT teams adopting agentic solutions to accelerate software development and improve SDLC practices.
- **FR-002**: Lemo MUST support both knowledge access (find, navigate, explain, connect framework content) and framework application (apply guidance to teams/processes/situations and generate useful deliverables).
- **FR-003**: Lemo MUST use the framework as the sole authoritative source for framework-specific guidance.
- **FR-004**: Lemo MUST help users discover relevant framework areas from a natural-language description of their situation.
- **FR-005**: Lemo MUST support different audiences and responsibilities without requiring fixed job titles before use.
- **FR-006**: Lemo MUST generate outputs useful for people and other AI agents.
- **FR-007**: Lemo MUST present outputs in a human-friendly visual form and export them in machine-readable formats.
- **FR-008**: Lemo MUST run locally as much as possible, without requiring public hosting or ongoing hosting costs for the primary local MCP design.
- **FR-009**: The intended primary conversational client MUST be Claude Desktop connected to a local MCP server; the product MUST disclose that Claude’s model runs in Anthropic’s cloud so prompts and retrieved passages may be sent to Anthropic even when MCP server, framework files, databases, and generated outputs remain local.
- **FR-010**: After a natural-language situation description, Lemo MUST be able to interpret the situation, identify likely framework domains/practices/skills, suggest scope, explain relevance, ask confirm/refine, and adjust detail to task and audience (not only job title).
- **FR-011**: Presentation levels (executive overview, detailed explanations, diagrams, templates, checklists, implementation-oriented documents) MUST be treated as output-depth choices, not assumptions about identity or authority, and MUST NOT be confused with the repository `presentation/` folder (out of scope).
- **FR-012**: Original framework Markdown files MUST remain the source of truth; Lemo MUST work with the existing directory structure rather than requiring reorganisation before use.
- **FR-013**: In this monorepo, `framework/` is the configured read-only development source path; distributed installs MAY point at an equivalent local checkout. User modifications to their copy are their responsibility; they choose when to update.
- **FR-014**: Lemo MUST provide a framework knowledge catalogue making content discoverable and navigable from concepts or situations, covering the catalogue concept types listed in design source §4 (overview/principles, domains, practices, processes, skills/capabilities, roles, maturity criteria if defined, outcomes, glossary, relationships/dependencies/prerequisites/cross-references, versions/provenance). Framework concept relationships are **mixed** (explicit and implicit); Phase 1 inspection MUST document both; the catalogue uses explicit links where present and may add inferred candidates where implicit.
- **FR-015**: Derived relationships MUST be labelled inferred and MUST NOT be presented as official framework statements unless validated.
- **FR-016**: For framework-specific answers, Lemo MUST behave as: explicitly covered → answer with source references; partially covered → explain what is and is not specified; not covered → state non-coverage and MUST NOT invent a framework position or silently fill gaps with general engineering advice as framework guidance. This includes when the user explicitly asks for general advice outside the framework: Lemo MUST always abstain outside framework coverage (no general-knowledge mode).
- **FR-017**: Answers MUST distinguish explicit framework requirements, framework-stated recommendations, and the assistant’s interpretation/synthesis.
- **FR-018**: Reasoning over retrieved passages MUST remain traceable to evidence and MUST NOT create unsupported framework requirements, practices, maturity levels, roles, or outcomes.
- **FR-019**: Enforcement of FR-016–FR-018 MUST NOT rely on prompts alone; retrieval quality, source traceability, answer-support checks, and negative tests are required.
- **FR-020**: Retrieval MUST provide relevant framework passages as evidence for conversational reasoning (RAG retrieves; the conversational model composes the answer). Knowledge, retrieval, and reasoning concerns MUST remain separable.
- **FR-021**: Starting retrieval approach MUST be hybrid, metadata-aware, hierarchical (semantic/vector, keyword, metadata filters, hierarchical context; optional reranking later if evaluation requires). Graph RAG / agentic retrieval are NOT starting requirements.
- **FR-022**: Ingestion MUST be able to read existing Markdown, parse headings/sections, extract available metadata, chunk coherently, preserve source paths/headings/parent context, generate embeddings locally where practical, and index text/embeddings/metadata.
- **FR-023**: The design MUST distinguish framework knowledge, skills (reusable application of knowledge), and workflows (combinations of skills/steps), with skill entries able to carry the fields listed in design source §7, discoverable via MCP and documentation, without introducing unsupported requirements.
- **FR-024**: Application capabilities listed in design source §8 are in scope **subject to what the framework actually supports** (search/browse/explain, practice lookup/comparison, relationship exploration, assessment if criteria exist, gap analysis, grounded recommendations, roadmaps/action plans, RACI only with sufficient evidence, operating models, process/SDLC descriptions/diagrams, executive summaries/reports, agentic-adoption exploration).
- **FR-025**: Lemo MUST generate deliverables and MUST NOT maintain or update external backlogs or project-management systems.
- **FR-026**: Deliverables MUST use a consistent internal structured representation renderable to human and machine formats; planning representations MUST NOT force a single methodology (backlog vs waterfall plan vs Gantt visualisation remain distinct).
- **FR-027**: JSON with documented JSON Schema is the leading canonical machine-readable format (YAML may be additional). Human formats include at least the candidates in design source §9 (Markdown, Mermaid, tables/charts, Gantt/roadmap views, CSV, SVG or PDF) as selected for delivery.
- **FR-028**: Structural validity and content quality/grounding MUST be separate checks.
- **FR-029**: MCP is an access adapter, not the core architecture; business logic MUST NOT depend on Claude or MCP so it can be reused by other interfaces.
- **FR-030**: MCP MAY expose tools, resources/resource templates, and prompts as catalogued in design source §10; the published capability catalogue MUST reflect actually implemented capabilities, not aspirational entries, and MUST stay aligned with the live server.
- **FR-031**: MCP “skills” are not a universal portable protocol primitive; product skills MUST be represented via documented instructions, prompts, resources, and workflows as appropriate to the client.
- **FR-032**: Optional MCP features MAY be used only where supported by the actual client (especially Claude Desktop); protocol availability MUST NOT be assumed to equal client support.
- **FR-033**: Architecture MUST be hexagonal (ports and adapters) as a modular monolith rather than microservices; splitting a module requires concrete evidence of need.
- **FR-034**: Conceptual separation MUST include inbound local MCP adapter, application use cases, domain rules, outbound ports, and outbound adapters for retrieval store, structured store, filesystem, local embedding, and rendering — with MCP tools calling use cases and no DB access directly from MCP handlers or domain entities.
- **FR-035**: Vector/retrieval store and structured operational store roles follow design source §12 (searchable chunks/embeddings/metadata vs structured operational records). Original Markdown remains source of truth; retrieval index is derived; structured store holds operational data. Both are local.
- **FR-036**: Framework versioning behaviour MUST follow design source §13 decided directions (semver releases, record version/commit, detect local mods, no silent overwrite of customisations, reindex on relevant changes, associate historical deliverables with framework version/commit, independent assistant vs framework versions, cite local-only content distinctly).
- **FR-037**: Intended installation experience: Claude Desktop on host; local MCP via Docker image containing server/app/dependencies; stdio; no public HTTP endpoint required for primary path; persist framework/config/databases/logs/outputs outside replaceable container; Compose and install scripts; Windows/macOS/Linux; multi-arch as needed. A supported **non-Docker local runtime** MUST also be first-class when Docker is unavailable or blocked; Docker/Compose remains the preferred path but MUST NOT be the only supported runtime.
- **FR-038**: Security MUST follow local-first least privilege: allowlisted directories; framework read-only by default; outputs separate from framework source; no arbitrary filesystem/shell access; per-tool permissions; separate confidential org/assessment data from reusable framework knowledge; avoid logging secrets/sensitive content unnecessarily; never put secrets in prompts/reports/logs.
- **FR-039**: Diagnostics MUST provide useful local observability without hosted monitoring, including the diagnostic concerns listed in design source §16, distinguishing application/framework revisions and local modifications without treating all customisations as errors.
- **FR-040**: Quality assurance MUST cover conversational answers and deliverables: retrieval relevance, grounding/traceability, completeness/consistency, fact vs interpretation, abstention, structural validity, cross-representation consistency, and regression after framework/retrieval/prompt/schema/model changes — including negative tests for uncovered questions.
- **FR-041**: Documentation is first-class for people and agents: framework catalogue, MCP capabilities, schemas, deliverables, security, installation, compatibility; agents use MCP and/or file-based exports; catalogues and schemas discoverable, versioned, aligned with implementation.
- **FR-042**: All Lemo scaffolding, code, Speckit/AWP artifacts, docs, schemas, tests, Docker assets, scripts, and runtime data MUST live under `assistant/`. `framework/` is read-only for Lemo writes. `presentation/` MUST remain untouched. Do not place `.specify/`, `agentic-sdlc/`, or `specs/` at monorepo root. No backlog work to reorganise the framework.
- **FR-043**: Delivery is a full product track (production quality from the outset). Speckit owns feature SDD; AWP owns backlog cadence; they MUST stay linked. Design discussion remains `assistant/base.md`; AWP agreement lives under `assistant/agentic-sdlc/` and MUST NOT overwrite the design doc.
- **FR-044**: Phase intent order in design source §22.3 (0 tooling → 1 inspection → 2 RAG/grounding → 3 hex/MCP/health → 4 catalogue/skills → 5 capabilities/deliverables → 6 packaging/security/diagnostics/QA) constrains delivery sequencing; detailed tasks live in Speckit/AWP artifacts, not as a second competing plan inside the design doc.

### Open questions carried forward *(not answered in this spec)*

Open questions in `design-source/base.md` remain open **except** items already resolved in §19 / in-section (notably **5.5–5.6** always-abstain, **§21 relationship model = mixed**, and Docker/non-Docker clarification). Still open (non-exhaustive): **1.1–1.4, 2.1–2.5, 3.1–3.8, 4.1–4.7, 5.1–5.4, 6.1–6.8, 7.1–7.8, 8.1–8.9, 9.1–9.12, 10.1–10.8, 11.1–11.6, 12.1–12.6, 13.1–13.7, 14.1–14.9, 15.1–15.7, 16.1–16.7, 17.1–17.8, 18.1–18.6**, plus unchecked §20 rows. Track status in [`../OPEN-QUESTIONS.md`](../OPEN-QUESTIONS.md). **Do not invent new resolutions here.**

Clarifications resolved (2026-11-27):

- **§21 / 3.3 (Q1: C)**: Relationships between framework concepts are treated as **mixed**. Phase 1 inspection MUST document which links are explicit and which are implicit; the catalogue uses existing links where present and may identify inferred candidates (labelled inferred) where implicit.
- **5.5–5.6 (Q2: A)**: When the user asks for advice outside the framework — including an explicit request for general advice — Lemo MUST **always abstain** outside framework coverage. There is no general-knowledge mode that supplies non-framework guidance.
- **14.9 (Q3: B)**: A **supported non-Docker local runtime** is a first-class alternative when Docker is unavailable or blocked. Docker/Compose remains the preferred packaging path; non-Docker MUST be documented and supported, not an afterthought.

### Key Entities

- **Framework document / section**: Markdown source unit with path, headings, parent context, official vs local modification flags, version/commit provenance.
- **Catalogue concept**: Navigable framework concept (practice, process, skill, role, outcome, etc.) with metadata and source passage links.
- **Relationship**: Explicit or inferred link between concepts; inferred must be labelled.
- **Skill (product)**: Reusable application of framework knowledge (not an MCP protocol primitive).
- **Workflow**: Combination of skills/steps toward a broader outcome.
- **Retrieval chunk / evidence passage**: Searchable unit returned as grounding evidence.
- **Assessment / gap analysis / plan / deliverable**: Structured operational artefacts with evidence, provenance, and renderings.
- **MCP tool / resource / prompt**: Adapter-facing capability descriptions aligned to implemented use cases.
- **Installation record**: Framework version, commit, update metadata, local modification detection state.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: A user can complete situation → proposed scope → grounded answer or clear abstention for a representative in-framework and out-of-framework question without selecting a job title.
- **SC-002**: 100% of framework-specific claims in evaluated answers either cite framework evidence or are explicitly labelled as interpretation/synthesis; uncovered questions abstain in negative tests (no silent invented framework guidance).
- **SC-003**: Inferred relationships, when shown, are labelled inferred in 100% of sampled cases.
- **SC-004**: Official vs locally modified vs locally added content is distinguishable in sampled citations/deliverables.
- **SC-005**: At least one end-to-end human-readable and one machine-readable export of the same structured deliverable preserve agreed fields (identity, evidence, framework references, provenance).
- **SC-006**: Primary client path works locally over stdio MCP without requiring a public endpoint; framework source remains unmodified by Lemo write operations in default configuration.
- **SC-007**: Health/diagnostic output reports application and framework identity/modification visibility; evaluation suite includes retrieval, grounding, abstention, and deliverable validity checks.
- **SC-008**: No Lemo Speckit/AWP/implementation artifacts are placed in `framework/` or `presentation/`; all Lemo project artifacts remain under `assistant/`.

## Assumptions

Only decisions **already recorded** in the design source (especially §19 and §22) are treated as given. No new product assumptions are introduced here to close open questions.

- Design source §19 decisions (product, Claude Desktop, local MCP/stdio, hexagonal modular monolith, Markdown source of truth, hybrid RAG direction, ChromaDB/SQLite roles, framework-only answer policy, skills catalogue direction, deliverable/export boundaries, platforms, Docker preference, least privilege, cloud limitation disclosure, diagnostics/QA expectations) apply as working agreements until explicitly revised in the design source.
- Clarifications accepted 2026-11-27: mixed relationships (inspect both); always abstain outside framework; first-class non-Docker runtime alongside preferred Docker.
- Design source §22 guardrails (assistant-only paths; `framework/` read-only; `presentation/` untouched; Speckit/AWP ownership split; phase intent order; `pro` / `lemo`) apply to delivery.
- Living canonical design is `assistant/base.md`; `design-source/base.md` / `_shared/design-source/base.md` must stay in sync with it.
- Open questions listed in the design source are unresolved dependencies for later clarify/plan/inspection work, not silent defaults.
- AWP `agentic-sdlc/backlog-lemo/pro/base.md` is the AWP agreement only — always cross-reference `assistant/base.md` for full design context.

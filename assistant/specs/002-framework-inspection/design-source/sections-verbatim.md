# Verbatim design extracts for 002-framework-inspection

**Full design source (complete, not shortened):** [base.md](./base.md) (symlink to `specs/_shared/design-source/base.md` ≡ `assistant/base.md`).

**Owned sections in this feature (verbatim below):** [0, 1, 2, 3, 4, 19, 20, 21, 22]

**Rule:** Do not drop requirements. This feature sequences delivery of these sections; undelivered sections remain in sibling features and in the program spec `001-lemo-full-product`.

---

<!-- verbatim extract: base.md section 0 lines 1-26 -->

Lemo — Local Engineering Management and Operations Assistant

Consolidated Discussion, Decisions, Design Notes and Open Questions

Document purpose

This is the single consolidated working document for the design
discussion of Lemo (local engineering management and operations
assistant). It brings together:

- The requirements and goals discussed.
- The architectural and product decisions reached so far.
- The design options and recommendations considered.
- The questions that remain open for later review.
- Delivery guardrails for Speckit + AWP (section 22).

It is primarily a living discussion record. Section 22 records path
boundaries and phase intent only; Speckit and AWP own the real
requirements, plans, backlog and tasks. Open questions are collected
here so they can be answered or adjusted later without interrupting the
broader design conversation.

Canonical open-question **text** lives under each numbered section below,
with a compact index in section 20. Speckit may keep a **status tracker**
(`assistant/specs/OPEN-QUESTIONS.md`) that maps those questions to features
and resolution state — it must not replace or rewrite question wording here.


<!-- verbatim extract: base.md section 1 lines 27-73 -->

1. Vision and goals

The goal is to create Lemo, a local AI-powered engineering management
and operations assistant based on an existing written framework for IT
teams adopting agentic solutions to accelerate software development and
improve SDLC practices.

“Local” here means the MCP server, framework files, databases and
generated outputs can remain on the user’s machine, without public
hosting or ongoing hosting costs. The primary conversational client is
Claude Desktop; Claude’s model runs in Anthropic’s cloud, so prompts and
retrieved passages may still be sent to Anthropic.

The assistant should help people understand and apply the framework in
practical situations. It should support both:

- Knowledge access: finding, navigating, explaining and connecting
  framework content.
- Framework application: helping users apply framework guidance to
  teams, processes and engineering situations, and generating useful
  deliverables.

The assistant should:

- Use the framework as the sole authoritative source for
  framework-specific guidance.
- Help users discover relevant framework areas from a natural-language
  description of their situation.
- Support different audiences and responsibilities without assuming
  fixed job titles.
- Generate useful outputs for people and other AI agents.
- Present outputs in a human-friendly visual form and export them in
  machine-readable formats.
- Run locally as much as possible, without requiring public hosting or
  ongoing hosting costs.

Open questions

1.1 Is the intended scope limited to engineering management and SDLC
    adoption, or should the assistant support adjacent organisational
    and product practices where the framework covers them?
1.2 Which user problems should be treated as the primary entry points?
1.3 What does success look like for an individual user, a team and an
    organisation?
1.4 Are there any additional boundaries on what the assistant may
    decide, generate or do on a user's behalf?


<!-- verbatim extract: base.md section 2 lines 74-114 -->

2. Users, situations and experience

The expected audience is broad. It may include developers, QA, product
people, technical leads, managers and CEOs. People may hold several
responsibilities, and fixed job titles do not reliably describe what
they need.

The assistant should therefore not require users to select a role before
they can begin. A user should be able to describe a problem, goal or
situation in ordinary language.

The assistant can then:

1. Interpret the situation.
2. Identify likely framework domains, practices and skills.
3. Suggest a relevant scope.
4. Explain why that scope is relevant.
5. Ask the user to confirm or refine it.
6. Adjust the level of detail to the task and audience rather than
   relying only on a job title.

Possible presentation levels (depth and format of assistant output —
not the repository’s `presentation/` folder) include an executive
overview, detailed practice explanations, technical diagrams, templates,
checklists and implementation-oriented working documents. These are
presentation choices, not assumptions about a person's identity or
authority.

Open questions

2.1 What should the first interaction look like when a user describes a
    situation?
2.2 How should the assistant propose and confirm scope without asking
    too many questions?
2.3 How should it adapt depth and terminology to the user's apparent
    need?
2.4 Should users be able to save preferred scopes or working contexts
    locally?
2.5 What should happen when a user's situation spans several framework
    domains?


<!-- verbatim extract: base.md section 3 lines 115-153 -->

3. Framework source and structure

The framework currently exists as a directory of Markdown (.md) files.
In this repository that content lives under `framework/`. The original
files should remain the source of truth. The assistant should work with
the existing directory structure rather than requiring the framework to
be reorganised before it can be used.

The central framework is hosted on GitHub. Users install a local copy
and run the assistant locally. For Lemo development in this monorepo,
`framework/` is the configured read-only source path; distributed
installs may point at an equivalent local checkout. If users modify
their local copy, those modifications are their responsibility. They
can pull the latest official version when they want to update.

A structured inspection of the framework’s directory tree, metadata and
cross-references is still required (see section 21 and build Phase 1).
Findings from that inspection should be written under `assistant/`, not
into `framework/`.

Open questions

3.1 What is the exact directory structure and format of the existing
    Markdown framework?
3.2 Do the documents use consistent headings, identifiers, front matter,
    tags or cross-references?
3.3 Do the documents explicitly describe relationships between
    practices, principles, processes, skills, roles, responsibilities
    and outcomes?
3.4 Where relationships are implicit, should the assistant identify
    candidate links by analysing the documents?
3.5 How should inferred relationships be distinguished from
    relationships explicitly stated by the framework?
3.6 Which framework concepts need stable identifiers?
3.7 How should duplicate, overlapping or differently named concepts be
    handled?
3.8 Should users be able to navigate the framework starting from a
    problem, practice, skill, process, role or desired outcome?


<!-- verbatim extract: base.md section 4 lines 154-193 -->

4. Framework knowledge catalogue and relationships

A framework knowledge catalogue should make the content discoverable and
navigable. It should allow users and agents to start from a concept or
situation and find relevant material and related concepts.

Potential catalogue concepts include:

- Framework overview and principles.
- Domains and subdomains.
- Practices and their descriptions.
- Processes and workflows.
- Skills and capabilities.
- Roles and responsibilities.
- Maturity levels and assessment criteria, if defined by the framework.
- Outcomes and expected results.
- Glossary and terminology.
- Relationships, dependencies, prerequisites and cross-references.
- Framework versions and provenance.

Relationships may be explicit in the source documents or may need to be
derived by analysing references and context. Any derived relationship
should be labelled as inferred and should not be presented as an
official framework statement unless validated.

Open questions

4.1 Which of these concepts are explicitly represented in the source
    files?
4.2 Which relationships are explicit, and which are implicit?
4.3 What relationship types are useful (for example, prerequisite,
    supports, depends on, related to, implements or contributes to)?
4.4 Should inferred relationships be reviewed or confirmed by a
    framework maintainer?
4.5 How should the catalogue preserve the original source path, heading
    and relevant passage for each entry?
4.6 What metadata is already present, and what additional metadata is
    necessary?
4.7 How should the catalogue handle changes between framework versions?


<!-- verbatim extract: base.md section 19 lines 888-933 -->

19. Decisions and working agreements captured so far

The following is the consolidated record of decisions or strong design
directions reached in the discussion. They can be revised if new
information changes the design.

| Area | Current agreement or direction |
|------|--------------------------------|
| Product | Local AI-powered engineering management and operations assistant (Lemo) grounded in the existing framework |
| Primary client | Claude Desktop |
| Integration | Local MCP server |
| Transport | Local stdio; no public endpoint required |
| Architecture | Hexagonal architecture (Ports and Adapters) |
| Application shape | Modular monolith rather than microservices |
| Core separation | MCP is an adapter; business logic is independent of Claude and MCP |
| Framework source | Existing Markdown files remain the source of truth |
| Framework repository | Central GitHub repository, with independent local installations |
| Retrieval | Hybrid, metadata-aware, hierarchical RAG as the starting approach |
| Vector store | ChromaDB |
| Structured store | SQLite where structured operational persistence is needed |
| Local processing | Local indexing/embedding is preferred where practical; conversational reasoning via Claude may still use Anthropic’s cloud |
| Answer policy | Framework-only authority for framework-specific answers; identify gaps instead of inventing |
| Reasoning | Claude can interpret and explain retrieved evidence, while keeping claims traceable |
| User experience | Natural-language discovery and flexible scope; do not require fixed job titles |
| Skills | Provide a discoverable framework skills catalogue and reusable skill-like workflows |
| Application value | Support practical application of the framework, not only document search |
| Deliverables | Generate useful artefacts for people and other agents |
| Planning formats | Support different representations; do not force backlog or waterfall methodology |
| Machine format | JSON with documented schemas is the leading canonical option |
| Human formats | Markdown, Mermaid and other suitable visual/export formats |
| External systems | Generate/export deliverables only; do not maintain external backlogs or project-management systems |
| Agent access | Both MCP-based and file-based consumption |
| MCP documentation | Complete, discoverable capability reference for people and agents |
| Framework updates | Users choose when to update their local copy |
| Local changes | Detect and distinguish local modifications; do not silently overwrite them |
| Platforms | Windows, macOS and Linux targeted from the start |
| Packaging | Docker/Compose and installation scripts are the preferred direction |
| Persistence | Data and outputs remain outside the replaceable container |
| Security | Least privilege, explicit local directory permissions, confidential assessment data |
| Cloud limitation | Claude model runs in Anthropic's cloud; local MCP does not imply fully local inference |
| Diagnostics | Local logs, health check, diagnostic report and customisation visibility |
| QA | Test retrieval, grounding, abstention, deliverable validity and regression |
| Framework relationships (resolved 2026-11-27) | Mixed explicit and implicit; Phase 1 inspection documents both; inferred links labelled |
| Outside-framework advice (resolved 2026-11-27) | Always abstain outside framework coverage; no general-knowledge mode |
| Docker unavailable (resolved 2026-11-27) | First-class non-Docker local runtime required; Docker/Compose remains preferred |


<!-- verbatim extract: base.md section 20 lines 934-980 -->

20. Consolidated open-question checklist

This section provides a compact index of the major unresolved areas. The
detailed questions are in the numbered open-question lists under
sections 1–18 above.

- [ ] Inspect the Markdown directory structure and representative
      files (3.1–3.8).
- [ ] Determine which framework relationships are explicit versus
      implicit (3.3–3.5, 4.2).
- [ ] Define the framework knowledge catalogue and stable concept
      identifiers (4.1–4.7).
- [ ] Define how inferred relationships are labelled and validated
      (4.3–4.4).
- [x] Confirm outside-framework abstention / no general-knowledge mode
      (5.5–5.6) — resolved 2026-11-27; see §19.
- [ ] Confirm evidence thresholds, conflict handling, synthesis
      labelling, and citation rules (5.1–5.4).
- [ ] Choose local embedding and keyword-search components (6.1–6.2).
- [ ] Validate chunking, metadata and retrieval against real framework
      content (6.3–6.8).
- [ ] Define the skill catalogue format and skill discovery behaviour
      (7.1–7.8).
- [ ] Select the framework-supported application capabilities
      (8.1–8.9).
- [ ] Define assessment and gap-analysis evidence requirements
      (8.2–8.5).
- [ ] Select the initial deliverable types (9.1–9.3).
- [ ] Define shared deliverable fields and individual JSON Schemas
      (9.2–9.4).
- [ ] Choose human-readable representations and export formats
      (9.5–9.11).
- [ ] Define how exported files are discovered by other agents (9.11).
- [ ] Specify MCP tools, resources, templates and prompts
      (10.1–10.4).
- [ ] Document actual MCP client compatibility (10.5, 10.8).
- [ ] Define domain/application boundaries and outbound ports
      (11.1–11.5).
- [ ] Define SQLite records, schemas and retention (12.1–12.6).
- [ ] Define GitHub release and local update behaviour (13.1–13.7).
- [ ] Define local customisation detection and conflict handling
      (13.3–13.5, 16.3–16.5).
- [ ] Specify Docker packaging and per-OS installation (14.1–14.9).
- [ ] Define filesystem permissions and sensitive-data handling
      (15.1–15.7).
- [ ] Define diagnostics and health-check contents (16.1–16.7).
- [ ] Build the evaluation dataset and regression tests (17.1–17.8).
- [ ] Define human and agent documentation requirements (18.1–18.6).


<!-- verbatim extract: base.md section 21 lines 981-992 -->

21. Phase 1 relationship gate (model resolved; inspection pending)

**Product model (resolved 2026-11-27):** Framework concept relationships
are **mixed** — both explicit and implicit. See §19. Inferred links must
be labelled and must not be presented as official framework statements
unless validated.

Phase 1 (see §22.3) does **not** reopen that product decision. It
inspects `framework/` read-only and writes findings under `assistant/`
to:

1. Document concrete **explicit** relationship mechanisms with examples.
2. Document concrete **implicit** / inferred-candidate evidence with
   examples.
3. Recommend catalogue / stable-ID strategy (default direction: hybrid
   MANIFEST id + section anchors; inferred labelled).

Remaining open work is factual inventory (3.1–3.8, related 4.x), not
choosing between pure-explicit vs pure-implicit product models.


22. Delivery guardrails (Speckit + AWP)

This section is preparatory only. It sets path boundaries and phase
intent so Speckit and AWP do not pollute the monorepo. It is not the
implementation plan, backlog, or task list — those live in Speckit and
AWP artifacts under `assistant/`.

22.1 Ownership

| Artifact | Owner |
|----------|--------|
| Design discussion, decisions, open questions | This file (`assistant/base.md`) |
| Feature specs, plans, Speckit tasks, implement/converge | Speckit (rooted under `assistant/`) |
| AWP agreement, requirements, tech-specs, backlog, cadence | AWP (`assistant/agentic-sdlc/…`; do not overwrite this design doc) |

- Full product build: AWP type `pro`, backlog name `lemo` (unless renamed).
- Speckit and AWP must stay linked (cite each other); do not run two
  unlinked competing plans.
- Seed AWP from this design doc (`userSourceFile: "base.md"`,
  `appDir: assistant`).

22.2 Hard path boundaries

- All Lemo scaffolding, code, specs, AWP artifacts, docs, schemas,
  tests, Docker assets, scripts, and runtime data live under `assistant/`.
- `framework/` is read-only for Lemo. Never write Speckit/AWP output,
  generated deliverables, or reorganised content into it.
- `presentation/` is out of scope and must remain untouched.
- Do not place `.specify/`, `agentic-sdlc/`, or `specs/` at monorepo root.
- Runtime: read `framework/` via configured path; write only under
  assistant-owned (or other user-configured) dirs outside `framework/`
  and `presentation/`.
- Non-goals: no Speckit/AWP inside `framework/` or `presentation/`; no
  “reorganise the framework” backlog work.

22.3 Phase intent (outline only — detail in Speckit/AWP)

Deliver in order on one production-quality product track. Expand each
phase in Speckit features and AWP tasks; do not duplicate that detail
here.

| Phase | Intent |
|-------|--------|
| 0 | Init Speckit + AWP under `assistant/`; encode boundaries in constitution and AWP risks |
| 1 | Inspect `framework/`; resolve explicit vs implicit relationships (section 21); write findings under `assistant/` only |
| 2 | Ingest, hybrid RAG, grounding and abstention |
| 3 | Hexagonal core, MCP adapter, health |
| 4 | Knowledge catalogue and skills discovery |
| 5 | Application capabilities and deliverables |
| 6 | Packaging, security, diagnostics, QA hardening |

Human gates: after Speckit specify/plan; after Phase 1 relationship
decision; reject any write to `framework/` or `presentation/`.



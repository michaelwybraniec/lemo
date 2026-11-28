# Verbatim design extracts for 004-mcp-hex-core

**Full design source (complete, not shortened):** [base.md](./base.md) (symlink to `specs/_shared/design-source/base.md` ≡ `assistant/base.md`).

**Owned sections in this feature (verbatim below):** [10, 11, 12, 19, 20, 22]

**Rule:** Do not drop requirements. This feature sequences delivery of these sections; undelivered sections remain in sibling features and in the program spec `001-lemo-full-product`.

---

<!-- verbatim extract: base.md section 10 lines 464-570 -->

10. MCP interface and capability catalogue

MCP is an access adapter, not the core application architecture. The
business logic should not depend on Claude or MCP, so it can be reused
by other interfaces and integrations.

The MCP server may expose the following standard primitives:

Tools

Tools are actions an AI client can invoke. Candidate tools include:

- Search framework.
- Retrieve a practice or concept.
- Explain a framework topic.
- Explore relationships.
- Discover relevant skills.
- Assess a team or situation.
- Analyse gaps.
- Generate recommendations.
- Generate a roadmap or action plan.
- Generate a RACI view where supported.
- Generate diagrams and reports.
- Validate a generated deliverable.

The final catalogue should reflect actual implemented capabilities, not
aspirational entries.

Resources and resource templates

Resources expose knowledge for clients to read. Potential resources
include:

- Framework overview.
- Domains and principles.
- Practices and processes.
- Glossary.
- Roles and responsibilities.
- Skills catalogue.
- Assessment criteria.
- Relationships and cross-references.
- Framework version and provenance information.

Resource templates can expose parameterised access to specific concepts
or items.

Prompts

Prompts can provide reusable task patterns, such as:

- Explain a practice.
- Explore a framework topic.
- Assess a team.
- Perform a gap analysis.
- Review an engineering process.
- Generate an improvement roadmap.
- Review an SDLC workflow.
- Prepare a leadership report.
- Explore adoption of agentic solutions.

Skills and reusable packages

MCP does not define a universal portable primitive called a "skill".
Framework/product skills (section 7) can be exposed through documented
instructions, prompts, resources and workflows. Compatibility depends on
the consuming client.

Additional MCP features

Potential optional features include resource subscriptions, argument
completion, elicitation, pagination, progress notifications, tasks and
server instructions. Support must be checked against the actual client,
especially Claude Desktop; protocol availability does not guarantee
client support.

Documentation requirement

The MCP should have a well-written MCP Server Reference and Capability
Catalogue for humans and AI agents. It should document:

- Every tool, resource, resource template and prompt.
- Purpose and intended use.
- Inputs, outputs and schemas.
- Errors and limitations.
- Examples.
- Framework grounding and provenance behaviour.
- Security and permission boundaries.
- Version information and compatibility.
- Supported optional MCP features.

The catalogue should be discoverable and kept aligned with the actual
server capabilities.

Open questions

10.1 Which operations should be tools versus resources or prompts?
10.2 Which framework resources should be exposed directly?
10.3 Which parameterised resource templates are useful?
10.4 Which reusable workflows should be provided as prompts or
     skill-like packages?
10.5 Which optional MCP features are supported by Claude Desktop?
10.6 How should the capability catalogue be generated or validated
     against the live server definitions?
10.7 What should other agents consume through MCP versus local exported
     files?
10.8 Which additional MCP clients should be tested?


<!-- verbatim extract: base.md section 11 lines 571-606 -->

11. Architecture: hexagonal design

The agreed architectural direction is hexagonal architecture (Ports
and Adapters), implemented as a modular monolith rather than
microservices. Splitting a module into a separate service would require
concrete evidence of need (see open question 11.6).

A conceptual separation is:

- Inbound adapter: local Python MCP server, exposing application
  capabilities to Claude Desktop.
- Application layer: use cases and orchestration, such as
  framework search, assessment, gap analysis, recommendations and
  deliverable generation.
- Domain layer: framework concepts and application business rules.
- Outbound ports: interfaces for framework retrieval, structured
  persistence, file access and rendering.
- Outbound adapters: ChromaDB, SQLite, local filesystem, local
  embedding model and Mermaid/rendering components.

MCP tools should call application use cases. Domain and application
logic should not know about Claude Desktop or MCP transport details.
Database access should happen through ports and adapters rather than
directly from MCP handlers or domain entities.

Open questions

11.1 Which domain concepts and business rules belong in the domain
     layer?
11.2 What are the exact application use cases?
11.3 Which outbound ports are required?
11.4 How should dependency injection and configuration be organised?
11.5 Which modules belong in the modular monolith?
11.6 What future evidence would justify splitting a module into a
     separate service?


<!-- verbatim extract: base.md section 12 lines 607-647 -->

12. Local data stores and persistence

Both ChromaDB and SQLite are part of the proposed local architecture,
serving different purposes.

ChromaDB

Intended for:

- Framework text chunks.
- Embeddings.
- Semantic retrieval.
- Source and section metadata used in retrieval.

SQLite

Intended for structured application data when persistence is needed,
such as:

- Team or organisational context.
- Assessments and assessment history.
- Gap-analysis results.
- Improvement plans and roadmaps.
- Structured relationships or records that need querying.

The original Markdown remains the source of truth. ChromaDB is a derived
searchable representation; SQLite stores structured operational data.
Both are local.

Open questions

12.1 Which structured records truly need persistence?
12.2 What schemas and relationships are needed in SQLite?
12.3 What retention and deletion rules should apply to assessment data?
12.4 How should database migrations be managed across application
     updates?
12.5 How should indexes be rebuilt if ChromaDB data is lost or becomes
     incompatible?
12.6 Should users be able to export or back up all structured local
     data?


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


<!-- verbatim extract: base.md section 22 lines 993-1046 -->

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



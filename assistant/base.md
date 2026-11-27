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

5. Framework-only answer policy and reasoning

   The framework is the sole authoritative source for framework-specific
   answers.

The assistant should behave differently depending on the evidence
available:

- Explicitly covered: answer from the framework and provide source
  references.
- Partially covered: explain what the framework says and identify
  what it does not specify.
- Not covered: state that the framework does not cover the
  question. Do not invent a framework position or silently fill the
  gap with general engineering advice.

Answers should distinguish:

- Explicit framework requirements.
- Recommendations stated by the framework.
- The assistant's interpretation or synthesis of framework evidence.

Claude may reason over retrieved framework passages, compare concepts,
explain relationships and compose an answer. That reasoning must remain
traceable to the evidence and must not create unsupported framework
requirements, practices, maturity levels, roles or outcomes.

A prompt alone is not sufficient to enforce this policy. Retrieval
quality, source traceability, answer-support checks and negative tests
are also needed.

Open questions

5.1 What should count as sufficient evidence to support an answer?
5.2 How should conflicting or ambiguous framework statements be handled?
5.3 How should the assistant label synthesis or interpretation?
5.4 Should answers always include source references, or only when
   framework claims are made?
5.5 (resolved 2026-11-27) Outside-framework questions — including
    explicit requests for general advice — are always abstained; do not
    fill with general engineering knowledge as framework guidance.
5.6 (resolved 2026-11-27) No separate general-knowledge mode; always
    abstain outside framework coverage.

6. Retrieval, indexing and RAG

   Retrieval-augmented generation (RAG) is intended to find relevant
   framework passages and provide them to Claude as evidence. RAG retrieves
   the information; Claude performs the reasoning and composes the
   conversational answer. The retrieval component does not need to generate
   the final answer itself.

The concerns should remain separate:

1. Knowledge: what the framework says.
2. Retrieval: how the system finds relevant content.
3. Reasoning: how Claude interprets and explains the retrieved evidence.

The recommended starting point is hybrid, metadata-aware, hierarchical
retrieval:

- Semantic/vector search for conceptually similar passages.
- Keyword search for exact terms, practice identifiers and phrases.
- Metadata filters such as domain, practice ID and content type.
- Hierarchical retrieval that preserves headings and parent context.
- Optional reranking later if evaluation shows it is needed.

Graph RAG or agentic retrieval is not a starting requirement.
Relationship-aware retrieval can be added if the framework's structure
and use cases justify it.

Ingestion concept

A local ingestion pipeline can:

1. Read the existing Markdown files.
2. Parse headings and meaningful sections.
3. Extract available metadata.
4. Split content into coherent chunks.
5. Preserve source file paths, headings and parent context.
6. Generate embeddings locally.
7. Index text, embeddings and metadata.

Potential metadata includes source path, section, domain, practice ID,
content type, framework version and whether the content is official or
locally modified.

Open questions

6.1 Which local embedding model should be used?
6.2 Which keyword-search mechanism should be used?
6.3 What chunking strategy best fits the actual Markdown structure?
6.4 Which metadata filters will be useful in real queries?
6.5 Is reranking necessary after initial retrieval?
6.6 How should changed files be detected and reindexed?
6.7 How should retrieval relevance and source selection be evaluated?
6.8 What retrieval evidence should be returned to Claude and exposed to
   users?

7. Skills catalogue and discovery

The framework is expected to include skills related to its subject
matter; the exact definition, count and documentation format remain to
be confirmed by inspection (section 3 / Phase 1). Those skills should be
made discoverable and usable in many situations.

The design should distinguish:

- Framework knowledge: principles, practices, processes, criteria and
  other authoritative content.
- Skills: reusable capabilities or ways of applying knowledge
  (product/domain skills — not an MCP protocol primitive; see
  section 10).
- Workflows: combinations of skills and steps used to achieve a
broader outcome.

A skill entry may include:

- Name and purpose.
- Situations in which it is useful.
- Related framework domains and practices.
- Inputs and expected outputs.
- Prerequisites.
- Related skills and workflows.
- Supporting framework references.

Skills should be discoverable through MCP and documented for both people
and AI agents. They must not introduce unsupported engineering
requirements.

Open questions

7.1 How does the framework define a skill?
7.2 Are skills already documented in a consistent format?
7.3 Which fields are available for each skill?
7.4 How are skills related to practices, processes, roles and outcomes?
7.5 Are there skill dependencies or recommended sequences?
7.6 Should a skill be directly invokable as an MCP tool, represented as
   a prompt, or provided as a reusable instruction/resource package?
7.7 How should users discover skills from a problem description?
7.8 How should skill content and references be versioned?

8. Application capabilities

   The assistant should do more than search and explain framework text. It
   should help users apply the framework to real engineering and
   organisational situations.

Candidate capabilities, subject to what the framework actually supports,
include:

- Framework search, browsing and explanation.
- Practice lookup and comparison.
- Exploration of relationships between framework concepts.
- Team or organisational maturity assessment, if criteria are defined.
- Gap analysis.
- Framework-grounded recommendations.
- Improvement roadmap and action-plan generation.
- RACI or responsibility views, only where sufficient framework
  evidence exists.
- Operating-model descriptions.
- Process and workflow descriptions.
- SDLC reviews and workflow diagrams.
- Executive summaries and reports.
- Exploration of agentic-solution adoption in software development and
SDLC practices.

The assistant should generate deliverables, not maintain or update
external backlogs or project-management systems.

Open questions

8.1 Which capabilities are directly supported by the framework?
8.2 What criteria and evidence are needed for an assessment?
8.3 How should gap analysis compare current evidence with framework
   expectations?
8.4 What makes a recommendation sufficiently grounded?
8.5 What inputs are needed for an improvement roadmap?
8.6 Does the framework support responsibility mapping such as RACI?
8.7 How should the assistant handle missing team information?
8.8 Which capabilities should be available to all users and which
   require more context?
8.9 Are there other high-value framework application scenarios to
   include?

9. Deliverables, representations and exports

    People and agents may need different representations of the same result.
    The assistant should use a consistent internal structured representation
    and render it into different human-readable and machine-readable
    formats.

Potential deliverables include:

- Assessment reports and maturity summaries.
- Gap reports.
- Improvement roadmaps and action plans.
- Backlog-style lists of proposed work.
- Sequential or waterfall-style plans.
- Gantt-style schedule visualisations.
- RACI and responsibility views, where supported.
- Operating models.
- Process descriptions and SDLC workflows.
- Mermaid diagrams.
- Executive summaries.
- Cross-team comparisons, where data and permissions allow.

A backlog is an ordered collection of work items; it is not the same
thing as a waterfall plan. A waterfall plan describes sequential stages
and milestones. A Gantt chart is a way to visualise a schedule. The
assistant should not force one planning method on all users.

A common work-item representation may include:

- Stable identifier.
- Title and description.
- Link to relevant framework practice(s).
- Supporting evidence.
- Expected outcome.
- Priority, if justified.
- Dependencies.
- Owner or responsible role, only when known or supported.
- Status, effort and dates, only when supplied or explicitly agreed.

Machine-readable outputs

JSON is the leading candidate for the canonical machine-readable format,
with a documented JSON Schema. YAML may be supported as an additional
representation.

Each distinct deliverable type can have its own schema, using shared
common fields where appropriate. Schemas should define stable
identifiers, dependencies, provenance, controlled vocabularies,
validation rules and schema versions.

Structural validity and content quality/grounding are separate checks.

Human-readable outputs

Potential formats include:

- Markdown.
- Mermaid diagrams.
- Tables and charts.
- Gantt or roadmap views.
- CSV.
- SVG or PDF.

The same underlying structured data should drive both human and machine
outputs so the different representations preserve meaning.

Open questions

9.1 Which deliverable types are essential?
9.2 Which fields should be common across all deliverables?
9.3 Which deliverables need distinct schemas?
9.4 Should JSON be the canonical representation for every deliverable?
9.5 Which human-readable formats should be supported first?
9.6 How should Mermaid be used for process, sequence, state and planning
   diagrams?
9.7 How should dates, effort and priority be represented when the user
   has not supplied them?
9.8 How should deliverables show evidence, scope, date, framework
   version and local modifications?
9.9 Where should generated files be saved, and how should users choose
   or configure the output directory?
9.10 What naming and directory conventions should generated files use?
9.11 How should other agents discover and consume exported files?
9.12 Confirm the boundary: generation and export only, with no external
    backlog or project-system maintenance.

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

13. Framework versioning, GitHub and local modifications

   The central framework is hosted on GitHub. Users install it locally and
   run it locally. They may modify their own copy; those modifications do
   not change the central authoritative framework. Users can pull the
   latest official version when they choose.

Recommended release approach:

- Official framework releases use semantic versioning: MAJOR.MINOR.PATCH.
- GitHub tags/releases identify official versions.
- Each installation records official framework version, commit SHA and
  installation/update information.
- The assistant detects local modifications and distinguishes official
  content from local changes.
- Updates should not silently overwrite user customisations.
- Reindexing occurs when relevant framework files change.
- Historical assessments and deliverables remain associated with the
  framework version and commit on which they were based.

Framework version and assistant software version are independent. A
compatibility matrix may be useful.

The assistant should identify whether retrieved content is official,
locally modified or locally added, and should not attribute local
guidance to the official framework.

Open questions

13.1 Which GitHub release/tag convention will be authoritative?
13.2 Should users update by release only, or may they choose a branch?
13.3 How should file-level modifications be detected?
13.4 How should renames, deletions and merge conflicts be presented?
13.5 Should the assistant support local extensions without changing core
   files?
13.6 How should the application and framework compatibility matrix be
   maintained?
13.7 How should local-only content be cited in answers and deliverables?

14. Installation, Docker and operating systems

   The intended experience is local installation with Claude Desktop on the
   host and a local MCP server running through Docker.

The proposed arrangement:

- Docker image contains the Python MCP server, application and
  dependencies.
- Claude Desktop runs on the host.
- Claude Desktop launches the local container and communicates with the
  MCP server through stdio.
- No public HTTP endpoint or public hosting is required.
- Framework files, configuration, databases, logs and generated
  deliverables persist outside the replaceable container, using host
  mounts or persistent volumes.
- Docker Compose and an install script can simplify setup and upgrades.

The installation process may check prerequisites, prepare directories
and configuration, pull the image and register the MCP server in Claude
Desktop.

The target is first-class support for Windows, macOS and Linux from the
beginning. The application code and container can be shared where
dependencies permit, while installation scripts and configuration paths
differ by operating system. Multi-architecture images may be needed for
amd64 and arm64.

Open questions

14.1 Which minimum OS versions should be supported?
14.2 Which Docker Desktop/Engine versions are required?
14.3 What exact installation experience should each OS have?
14.4 Should Windows use PowerShell and macOS/Linux use shell scripts?
14.5 Which CPU architectures must be supported?
14.6 How should the installer detect and repair an incomplete
   installation?
14.7 How should Claude Desktop MCP configuration be registered and
   updated safely?
14.8 How should application updates preserve local data and
   modifications?
14.9 What should happen if Docker is unavailable or blocked by
   organisational policy?

15. Security, privacy and permissions

    The design should follow local-first principles and least privilege.

Proposed safeguards:

- Allowlist only the directories the server needs: framework source,
  local databases/index, configuration and deliverable output.
- Treat framework source as read-only to the assistant by default.
- Keep generated outputs separate from original framework files.
- Avoid arbitrary filesystem and shell access.
- Give each tool only the permissions required for its task.
- Separate reusable framework content from confidential
  organisation/team assessment data.
- Treat assessments and organisation-specific information as
  confidential by default.
- Do not expose confidential deliverables broadly through MCP resources.
- Avoid logging sensitive content unnecessarily.
- Protect local secrets and never include them in prompts, reports or
logs.

Important cloud-processing constraint: Claude Desktop uses an Anthropic
cloud model. Prompts, retrieved framework passages and any assessment or
organisational information included in requests may be processed by
Anthropic. Local storage does not mean all model processing is local. If
a deployment requires that no information leave the machine, a local
language model would need to be considered instead.

Open questions

15.1 What exact filesystem paths should be allowlisted?
15.2 Which MCP tools need read access, write access or neither?
15.3 Should any user confirmation be required before generating or
   exporting sensitive reports?
15.4 What data should be excluded from logs?
15.5 What retention and deletion controls are required?
15.6 Is a local-model deployment a requirement for any target users?
15.7 How should access to confidential assessment outputs be controlled?

16. Diagnostics, observability and local source customisation

   The application should provide useful local diagnostics without
   requiring hosted monitoring.

Potential diagnostics include:

- Structured local logs.
- Correlation IDs for a request and its tool calls.
- Configurable log levels.
- Local health check.
- Diagnostic report.
- MCP server and configuration status.
- Database and framework-index status.
- Framework and application versions.
- Retrieval sources and validation outcomes.
- Errors, latency and indexing duration.

Logs should avoid unnecessary sensitive user content.

The health and diagnostic view should distinguish:

- Application release and source revision.
- Framework release and source revision.
- Framework file modifications.
- Configuration or prompt customisations.
- Modified, added or untracked application source files.
- Database/index health.

Local modifications are not automatically errors. Updates should not
silently overwrite source customisations. The system should make
conflicts visible and let the user decide whether to keep, merge or
restore changes.

A clean separation between official application code, user
configuration, framework files, databases, generated outputs and
optional extensions will make this safer.

Open questions

16.1 What checks belong in the health check?
16.2 What information should the diagnostic report contain?
16.3 How should modified, added and untracked source files be detected?
16.4 Should source-code customisations be supported through a formal
   extension mechanism?
16.5 How should updates handle customised source files?
16.6 Which retrieval and validation details should be logged?
16.7 How can diagnostics be useful without disclosing confidential
   content?

17. Quality assurance and evaluation

   Quality assurance must cover both conversational answers and generated
   deliverables.

Important checks include:

- Retrieval correctness and relevance.
- Framework grounding and source traceability.
- Completeness and consistency.
- Correct distinction between framework facts and interpretations.
- Abstention when the framework does not cover a question.
- Structural validity of generated JSON and other formats.
- Semantic consistency across different representations.
- Regression after changes to the framework, retrieval, prompts,
  schemas or model configuration.

A test dataset should include representative questions, expected answer
properties, expected framework references and sample deliverables.
Negative tests are especially important: when the framework does not
cover a question, the assistant must say so rather than invent general
engineering advice.

Open questions

17.1 Who will create and maintain the evaluation dataset?
17.2 Which representative user scenarios should be included?
17.3 How should expected supporting references be recorded?
17.4 What thresholds define acceptable retrieval and grounding quality?
17.5 How should abstention be evaluated?
17.6 How should deliverable schemas and provenance be validated?
17.7 How should regressions be detected after a framework release?
17.8 Should human review be part of evaluation for inferred
     relationships and generated recommendations?

18. Documentation and reuse by people and agents

   Documentation is a first-class part of the solution, not an
   afterthought.

The documentation should explain the framework catalogue, MCP
capabilities, schemas, deliverables, security boundaries, installation
and compatibility. It should serve both:

- People who need to understand and use the assistant.
- AI agents that need to discover and consume its capabilities and
  outputs.

Other agents should be able to use both:

- MCP-based access to exposed tools and resources.
- File-based access to exported deliverables and documented schemas.

The capability catalogue and JSON Schemas should be discoverable,
versioned and kept aligned with the actual implementation.

Open questions

18.1 What documentation should ship with the installer?
18.2 Should there be separate user, administrator, developer and
   agent-consumer guides?
18.3 Where should schemas and capability descriptions be stored?
18.4 How should documentation versions match application and framework
   versions?
18.5 What discovery conventions should other agents use for exported
   files?
18.6 Should sample deliverables and integration examples be included?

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

20. Consolidated open-question checklist

This section provides a compact index of the major unresolved areas. The
detailed questions are in the numbered open-question lists under
sections 1–18 above.

- [x] Inspect the Markdown directory structure and representative
      files (3.1–3.8) — evidenced 2026-11-27 in `assistant/docs/framework-inventory/` + `framework-inspection.md`.
- [x] Determine which framework relationships are explicit versus
      implicit (3.3–3.5, 4.2) — evidenced in report §§3–5 (mixed; inferred labelled).
- [x] Define the framework knowledge catalogue and stable concept
      identifiers (4.1–4.7) — evidenced 2026-11-27 in `assistant/data/catalogue/` + ADR-0004 (hybrid ids; `type`+`manifest_kind`).
- [x] Define how inferred relationships are labelled and validated
      (4.3–4.4) — inferred labelled in rebuild/MCP; **v1 no maintainer gate** (`docs/skills-catalogue.md` §4.4).
- [x] Confirm outside-framework abstention / no general-knowledge mode
      (5.5–5.6) — resolved 2026-11-27; see §19.
- [x] Confirm evidence thresholds, conflict handling, synthesis
      labelling, and citation rules (5.1–5.4) — encoded in GroundingPort 2026-11-27; longer eval may refine.
- [x] Choose local embedding and keyword-search components (6.1–6.2)
      — ADR-0001 + eval (hashing-bow-v0 default / MiniLM preferred; FTS5; RRF).
- [ ] Validate chunking, metadata and retrieval against real framework
      content (6.3–6.8) — provisional defaults in `003` research; confirm via longer eval / `007`.
- [x] Define the skill catalogue format and skill discovery behaviour
      (7.1–7.8) — curated `skills.json` + `skills_discover` 2026-11-27; Workflow deferred.
- [x] Select the framework-supported application capabilities
      (8.1–8.9) — curated `matrix.json` + `capability_list` 2026-11-27; GapAnalysis only enabled (ADR-0005).
- [x] Define assessment and gap-analysis evidence requirements
      (8.2–8.5) — refuse assess without criteria; gap items use framework_refs when retrieved (006).
- [x] Select the initial deliverable types (9.1–9.3) — GapAnalysis E2E only; ADR-0005 2026-11-27.
- [x] Define shared deliverable fields and individual JSON Schemas
      (9.2–9.4) — shared fields + `schemas/deliverables/` 2026-11-27.
- [x] Choose human-readable representations and export formats
      (9.5–9.11) — MD/Mermaid + append-only INDEX + `lemo://outputs/index` 2026-11-27.
- [x] Define how exported files are discovered by other agents (9.11)
      — INDEX.json + MCP resource `lemo://outputs/index` 2026-11-27.
- [x] Specify MCP tools, resources, templates and prompts
      (10.1–10.4) — ADR-0003 v0 + 005/006 tools (catalogue/skills/deliverables) 2026-11-27.
- [x] Document actual MCP client compatibility (10.5, 10.8)
      — stdio smoke + document-only Claude Desktop snippet 2026-11-27 (`007`); deeper Desktop matrix optional later.
- [x] Define domain/application boundaries and outbound ports
      (11.1–11.5) — ADR-0002 + `lemo/` hex + domain import lint 2026-11-27.
- [x] Define SQLite records, schemas and retention (12.1–12.6)
      — app DB skeleton + retention keep-until-user-deletes documented 2026-11-27 (`007`).
- [x] Define GitHub release and local update behaviour (13.1–13.7)
      — release tags only; never silent overwrite; ADR-0006 2026-11-27.
- [x] Define local customisation detection and conflict handling
      (13.3–13.5, 16.3–16.5) — content-hash inventory + diagnostics 2026-11-27.
- [x] Specify Docker packaging and per-OS installation (14.1–14.9)
      — Compose + native scripts + OS matrix notes 2026-11-27 (`docs/install.md`).
- [x] Define filesystem permissions and sensitive-data handling
      (15.1–15.7) — RO allowlist; confidential MCP redact; 15.6 not required 2026-11-27.
- [x] Define diagnostics and health-check contents (16.1–16.7)
      — MCP `diagnostics` + HealthReport 2026-11-27.
- [x] Build the evaluation dataset and regression tests (17.1–17.8)
      — pytest ship-gate suite (retrieval/grounding/abstain/deliverable/security) 2026-11-27.
- [x] Define human and agent documentation requirements (18.1–18.6)
      — install/security/eval docs + prior catalogue docs 2026-11-27.

21. Phase 1 relationship gate (model resolved; inspection accepted 2026-11-27)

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

Factual inventory for 3.1–3.8 is documented in
`assistant/docs/framework-inspection.md` (awaiting human acceptance).
Remaining related 4.x catalogue productisation continues in Speckit `005`.
Do **not** reopen pure-explicit vs pure-implicit product models.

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
- **Speckit defines; AWP ships.** Speckit owns specify/plan/Speckit-tasks.
  Day-to-day execution and commits use `awp next` only — do not run
  Speckit implement and AWP next as parallel executors on the same work.
  AWP refine aligns backlog to Speckit chronology; it must not shorten
  this design doc or replace Speckit specs.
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


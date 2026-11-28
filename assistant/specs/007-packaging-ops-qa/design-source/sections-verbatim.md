# Verbatim design extracts for 007-packaging-ops-qa

**Full design source (complete, not shortened):** [base.md](./base.md) (symlink to `specs/_shared/design-source/base.md` ≡ `assistant/base.md`).

**Owned sections in this feature (verbatim below):** [13, 14, 15, 16, 17, 18, 19, 20, 22]

**Rule:** Do not drop requirements. This feature sequences delivery of these sections; undelivered sections remain in sibling features and in the program spec `001-lemo-full-product`.

---

<!-- verbatim extract: base.md section 13 lines 648-686 -->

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


<!-- verbatim extract: base.md section 14 lines 687-730 -->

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


<!-- verbatim extract: base.md section 15 lines 731-769 -->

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


<!-- verbatim extract: base.md section 16 lines 770-819 -->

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


<!-- verbatim extract: base.md section 17 lines 820-854 -->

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


<!-- verbatim extract: base.md section 18 lines 855-887 -->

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



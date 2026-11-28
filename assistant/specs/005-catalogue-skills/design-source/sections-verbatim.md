# Verbatim design extracts for 005-catalogue-skills

**Full design source (complete, not shortened):** [base.md](./base.md) (symlink to `specs/_shared/design-source/base.md` ≡ `assistant/base.md`).

**Owned sections in this feature (verbatim below):** [4, 7, 19, 20, 22]

**Rule:** Do not drop requirements. This feature sequences delivery of these sections; undelivered sections remain in sibling features and in the program spec `001-lemo-full-product`.

---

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


<!-- verbatim extract: base.md section 7 lines 292-334 -->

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



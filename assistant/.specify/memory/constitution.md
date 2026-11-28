# Lemo Constitution

## Core Principles

### I. Assistant-Scoped Delivery (NON-NEGOTIABLE)
All Lemo scaffolding, code, Speckit artifacts (`.specify/`, `specs/`), AWP
artifacts (`agentic-sdlc/`), docs, schemas, tests, Docker assets, scripts,
and runtime data MUST live under `assistant/`. Do not place `.specify/`,
`agentic-sdlc/`, or `specs/` at the monorepo root.

### II. Framework and Presentation Isolation (NON-NEGOTIABLE)
`framework/` is read-only source material for Lemo. Never write Speckit or
AWP output, generated deliverables, indexes as source, or reorganised
content into `framework/`. `presentation/` is out of scope and MUST remain
untouched. No backlog work to “reorganise the framework.”

### III. Framework Authority and Grounding
The existing Markdown framework is the sole authority for
framework-specific answers. Explicitly covered → answer with sources;
partially covered → state what is and is not specified; not covered →
**always abstain** (including when the user asks for general advice).
There is **no general-knowledge mode**. Claims must be traceable to
retrieved evidence. Distinguish framework requirements, framework
recommendations, and assistant interpretation/synthesis. Enforcement
MUST NOT rely on prompts alone (retrieval quality, citations, negative
tests required).

### IV. Mixed Relationships
Framework concept relationships are **mixed** (explicit and implicit).
Inferred links MUST be labelled and MUST NOT be presented as official
framework statements unless validated. Phase 1 inspection documents
examples; it does not reopen the mixed product decision.

### V. Hexagonal Modular Monolith
Architecture is hexagonal (ports and adapters) as a modular monolith.
MCP is an inbound adapter only — domain and application logic MUST NOT
depend on Claude Desktop or MCP transport types. Prefer ChromaDB for
retrieval embeddings/chunks and SQLite for structured operational data.
Original Markdown remains the source of truth; indexes are derived.

### VI. Production Quality From the Outset
Full product build (AWP type `pro`). Every phase ships production-ready
design, tests, security review, and documentation — no throwaway spikes
as the delivery track. **Speckit defines; AWP ships** (`awp next` only —
no dual Speckit implement). Keep Speckit and AWP linked.

## Path and Runtime Constraints

- Design discussion: `assistant/base.md` (do not overwrite with AWP
  agreement files; AWP agreement lives under `assistant/agentic-sdlc/`).
- Open-question **text** lives in `base.md`; Speckit may keep a status
  tracker (`specs/OPEN-QUESTIONS.md`) that does not rewrite wording.
- Runtime may read `framework/` via configured path; write only under
  assistant-owned or other user-configured directories outside
  `framework/` and `presentation/`.
- Primary client: Claude Desktop ↔ local MCP over stdio. Local storage
  does not imply fully local inference (Anthropic cloud model) — disclose.
- **Docker/Compose preferred; first-class non-Docker runtime required**
  when Docker is unavailable or blocked.
- Generate/export deliverables only; do not maintain external project
  management systems.
- Least privilege: allowlisted directories; framework read-only by
  default; confidential assessment data separated from framework
  knowledge. Local LLM is **not** required for v1.

## Development Workflow

1. Establish or refresh this constitution before feature work.
2. Speckit per feature: specify → clarify (as needed) → plan → checklist
   → tasks (define). Execution via AWP.
3. AWP: refine → start → one-task-at-a-time (`awp next` / commit).
4. Phase order: tooling → inspection → RAG/grounding → hex/MCP →
   catalogue/skills → capabilities/deliverables → packaging/QA.
5. Human gates: after Speckit specify/plan; after Phase 1 inspection
   acceptance; reject any proposed write to `framework/` or `presentation/`.

## Governance

- This constitution supersedes conflicting ad-hoc agent instructions for
  Lemo work in this repository.
- Amendments require an explicit update to this file and a note in
  `assistant/base.md` section 19 or 22 when boundaries change.
- PRs and agent runs MUST verify assistant-only paths and framework
  read-only behaviour.

**Version**: 1.1.0 | **Ratified**: 2026-11-27 | **Last Amended**: 2026-11-27 (clarity: abstain, mixed, non-Docker, Speckit/AWP split)

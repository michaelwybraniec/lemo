# Data Model: Lemo Program (001)

Shared conceptual entities for the full product. Phase features refine schemas; this document does **not** invent answers to open questions in `base.md`.

## Core entities

### FrameworkDocument / FrameworkSection
- **Meaning**: Markdown source unit under the framework tree  
- **Keys**: path, headings, parent context, content  
- **Flags**: official | locally_modified | locally_added  
- **Provenance**: framework version, git commit when known  
- **Rules**: source of truth; Lemo reads only by default

### CatalogueConcept
- **Meaning**: Navigable framework concept (practice, process, skill, role, outcome, glossary term, etc.)  
- **Links**: source path/heading/passage  
- **Relationships**: explicit and/or inferred (inferred must be labelled)

### Relationship
- **Types**: as discovered (prerequisite, supports, depends on, related to, …) — final vocabulary from Phase 1/4  
- **Provenance**: explicit in source vs inferred

### Skill (product)
- **Meaning**: Reusable way to apply framework knowledge (not an MCP protocol primitive)  
- **Fields**: per design §7 (purpose, situations, inputs/outputs, prerequisites, refs, …) as confirmed by inspection

### Workflow
- Combination of skills/steps toward a broader outcome

### EvidencePassage / RetrievalChunk
- Searchable unit returned as grounding evidence with metadata (path, section, domain, practice id, content type, version, official/local)

### Deliverable
- Structured artefact (assessment, gap report, roadmap, …) with stable id, evidence, framework refs, provenance, sensitivity  
- Renderings: canonical machine form (JSON + schema) + human forms (Markdown/Mermaid/…)

### Assessment / GapAnalysis / Plan
- Operational records (SQLite when persisted) tied to framework version/commit

### McpCapability
- Tool / resource / prompt descriptions aligned to **implemented** use cases only

### InstallationRecord
- App version, framework version/commit, update metadata, local modification detection state

## Storage mapping (program level)

| Concern | Store |
|---------|--------|
| Authoritative content | Framework Markdown files |
| Search / embeddings | ChromaDB (derived) |
| Operational structured data | SQLite |
| Exports | Files under assistant-owned or configured output dirs (never into `framework/`) |

## Open model questions

Remain as in design open questions (catalogue IDs, SQLite retention, skill field set, deliverable schema catalogue, etc.). Resolve in owning phases — do not invent here.

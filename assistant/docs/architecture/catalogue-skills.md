# Critical system: Catalogue & skills

**Owns:** knowledge catalogue entries/relations, browse/related, curated skills + NL discover.  
**Code:** `application/catalogue/`, `application/skills/`, `domain/catalogue/`, `adapters/catalogue_json/`  
**ADR:** [ADR-0004](../adr/ADR-0004-catalogue-persistence.md) · Docs: [`../skills-catalogue.md`](../skills-catalogue.md)

## Flow

```mermaid
flowchart TB
  Inspect[002 inspection evidence] --> Rebuild[catalogue rebuild]
  Rebuild --> JSON[(assistant/data catalogue JSON)]
  JSON --> CatSvc[CatalogueService]
  JSON --> Skills[SkillsService]
  Skills --> Retr[RetrievalService]
  MCP[MCP browse / related / skills_discover] --> CatSvc
  MCP --> Skills
```

## Responsibilities

| Piece | Role |
|-------|------|
| Rebuild | Produce catalogue from inspection / curated inputs |
| Store | JSON under `assistant/data/` (not in `framework/`) |
| Browse / related | Explicit + labelled inferred relations |
| Skills | Curated `skills.json` + discover via retrieval |
| §4.4 | v1: inferred labelled; **no** maintainer approval gate |

## Boundaries

- Hybrid IDs (MANIFEST id + anchors) from Phase 1 recommendation.
- Inferred relationships must stay labelled non-official.

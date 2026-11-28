# Pro Tech Specs (AWP index)

**Authority:** Detailed SDD lives in Speckit under `assistant/specs/`. This file is an AWP-facing summary — do not treat it as a shortened `base.md`.

## Pointers

| Concern | Speckit source |
|---------|----------------|
| Program FRs / stories | `specs/001-lemo-full-product/spec.md` |
| Chronology | `specs/SPECS.md` |
| OQ status | `specs/OPEN-QUESTIONS.md` |
| RAG / grounding | `specs/003-rag-grounding/` (research + contracts + data-model) |
| Hex / MCP v0 | `specs/004-mcp-hex-core/` |
| Catalogue / skills | `specs/005-catalogue-skills/` |
| Deliverables | `specs/006-capabilities-deliverables/` |
| Packaging / security / QA | `specs/007-packaging-ops-qa/` |
| UX defaults (§1–§2) | `docs/product-ux.md` |

## Technology stack

Python 3.11+ · MCP stdio · Claude Desktop · ChromaDB · SQLite (+ FTS5 provisional) · local embeddings (provisional MiniLM) · Docker/Compose + first-class native · JSON Schema · Markdown/Mermaid · Speckit · AWP

## Architecture

Hexagonal modular monolith under `assistant/src/lemo/`:

- `domain/` — no MCP/Chroma imports  
- `application/` — use cases  
- `ports/` — interfaces  
- `adapters/mcp_stdio|chroma|sqlite|fs_framework/`  
- composition root in `main.py`

MCP is inbound only. Framework Markdown is SoT; indexes are derived.

## Locked product constraints

- Always abstain outside framework (no general-knowledge mode)  
- Mixed relationships; inferred labelled  
- Docker preferred + first-class non-Docker  
- `assistant/` writes only; `framework/` RO; `presentation/` untouched  
- Disclose Anthropic cloud for Claude model  

## Provisional tech defaults (confirm at ship / ADR)

| Choice | Default | Speckit |
|--------|---------|---------|
| Embeddings | sentence-transformers all-MiniLM-L6-v2 | `003` research |
| Keyword | SQLite FTS5 | `003` research |
| Chunking | heading-first hybrid | `003` research |
| MCP v0 tools | health, search_framework, explain_topic | `004` contract |
| Local LLM | not required v1 | `007` / OQ 15.6 |

## Data stores

| Store | Role |
|-------|------|
| `framework/` Markdown | Authority (RO) |
| Chroma | Chunk embeddings + metadata |
| SQLite | FTS, ingest cursors, operational records |
| `assistant/outputs/` | Deliverable exports + INDEX.json |
| `assistant/docs/` | Inspection, ADRs, install, catalogues |

## Delivery

Speckit defines; AWP ships (`awp next`). Phase order: `002`→`007`.

---
*Index aligned to Speckit deepen + base.md clarity pass (2026-11-27)*

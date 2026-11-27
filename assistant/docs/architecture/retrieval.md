# Critical system: Retrieval & grounding

**Owns:** ingest, hybrid search, grounding / abstain policy, explain.  
**Code:** `application/retrieval/*`, `domain/grounding/`, `domain/retrieval/`, `adapters/chroma/`, `adapters/fs_framework/`  
**ADR:** [ADR-0001](../adr/ADR-0001-embeddings-and-keyword.md) · Eval: [`../evaluation/`](../evaluation/)

## Flow

```mermaid
sequenceDiagram
  participant C as MCP / CLI
  participant S as RetrievalService
  participant E as Embedder
  participant I as Index (Chroma + FTS)
  participant G as GroundingService

  C->>S: search / explain
  S->>E: embed query
  S->>I: vector + keyword
  I-->>S: ranked hits (RRF)
  S-->>C: hits + metadata
  C->>G: ground / abstain
  G-->>C: grounded answer or refuse
```

## Responsibilities

| Piece | Role |
|-------|------|
| Ingest | Chunk `framework/` → embeddings + keyword index under `assistant/data/index/` |
| Embedder | Local MiniLM default (remote API not required) |
| Retrieval | Hybrid vector + FTS; Reciprocal Rank Fusion |
| Grounding | Framework-only policy; abstain when unsupported |
| Explain | Orchestrates retrieval + grounding for topic explanations |

## Failure / degrade

- Framework path missing → search returns degraded `framework_unreachable` (no invent).
- Empty / cold index → health / diagnostics surface readiness; do not fabricate passages.

## Boundaries

- Read-only on `framework/`.
- Domain grounding policy must not import MCP or Chroma SDK.

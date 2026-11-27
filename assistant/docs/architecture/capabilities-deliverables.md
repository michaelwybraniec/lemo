# Critical system: Capabilities & deliverables

**Owns:** enable/refuse matrix, GapAnalysis generate/validate/render, outputs INDEX.  
**Code:** `application/capabilities/`, `application/deliverables/`, `domain/capabilities/`, `domain/deliverables/`, `adapters/capabilities_json/`, `adapters/outputs_fs/`  
**ADR:** [ADR-0005](../adr/ADR-0005-initial-deliverable-types.md) · Docs: [`../capability-matrix.md`](../capability-matrix.md) · Schemas: [`../../schemas/`](../../schemas/)

## Flow

```mermaid
sequenceDiagram
  participant C as MCP / CLI
  participant Cap as CapabilityService
  participant Del as DeliverableService
  participant G as Grounding / Retrieval
  participant Out as OutputsFsStore

  C->>Cap: capability_list / check
  Cap-->>C: enable or refuse + reason
  C->>Del: generate_deliverable GapAnalysis
  Del->>Cap: gate
  Del->>G: evidence
  Del->>Out: write MD/Mermaid + INDEX append
  Del-->>C: id / paths / validation
```

## Responsibilities

| Piece | Role |
|-------|------|
| Matrix | Curated JSON enable/refuse + evidence refs |
| Generate | **GapAnalysis** E2E only in v1; other types stub/refuse |
| Validate | JSON Schema under `assistant/schemas/` |
| Render | Markdown + Mermaid under `assistant/outputs/` |
| INDEX | Append-only registry of outputs |

## Boundaries

- No external backlog / PM system maintenance.
- Refuse unsupported capabilities with structured reasons.
- Confidential sensitivity: full files on disk; MCP index redacted.

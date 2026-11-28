# Contract: Retrieval and Grounding (003) — excellent

## Design authority

`assistant/base.md` §5–§6 · Program FR-016–FR-022 · always-abstain (5.5–5.6) · Clarify 2026-11-27

## Ports

```text
IngestPort.ingest(framework_root, *, full_rebuild=False) -> IngestReport
RetrievalPort.search(query, *, filters=None, top_k=8) -> list[RetrievalHit]
  # fuse vector + FTS5 via RRF (equal weight v1); score_fused = RRF score
GroundingPort.ground(query, *, hits=None, top_k=8) -> GroundingResult
```

## CLI surface (Phase 2)

Thin CLI under `assistant/` (exact module name at ship), wrapping the ports:

```text
lemo-rag ingest --framework-root <path> [--full-rebuild]
lemo-rag search --query "…" [--path-prefix …] [--top-k 8]
lemo-rag ground --query "…" [--top-k 8]
```

Names may use a project-consistent binary; behaviour MUST match ports. MCP/HTTP out of scope.

### Filters object

```json
{
  "path_prefix": "framework/…",
  "manifest_id": "…",
  "kind": "…",
  "official_or_local": "official|locally_modified|locally_added"
}
```

## JSON shapes

### IngestReport

```json
{
  "files_seen": 0,
  "files_changed": 0,
  "chunks_upserted": 0,
  "chunks_deleted": 0,
  "errors": [{"path": "…", "message": "…"}],
  "embedding_model": "all-MiniLM-L6-v2",
  "index_root": "assistant/data/index",
  "duration_ms": 0
}
```

### RetrievalHit

```json
{
  "chunk_id": "…",
  "text": "…",
  "score_fused": 0.0,
  "score_vector": 0.0,
  "score_keyword": 0.0,
  "path": "framework/…",
  "heading_path": ["…"],
  "parent_context": "…",
  "manifest_id": null,
  "official_or_local": "official",
  "framework_version": "…"
}
```

### GroundingResult

```json
{
  "status": "covered|partial|abstain",
  "policy_version": "grounding-v0",
  "claims": [
    {
      "text": "…",
      "kind": "requirement|recommendation|synthesis",
      "source_chunk_ids": ["…"]
    }
  ],
  "sources": [],
  "gaps": [],
  "abstain_reason": null
}
```

## Behavioural rules (normative)

1. `abstain` if inadequate hits **or** query outside framework — including explicit general-advice requests.
2. `covered` only when **all material aspects** of the query are supported by evidence; `partial` when some aspects are supported and **`gaps`** lists what is missing; never treat “≥1 hit” alone as `covered`.
3. Never emit `kind=requirement` without supporting `source_chunk_ids`.
4. Synthesis claims MUST use `kind=synthesis`.
5. Conflicting evidence → present both / partial; do not silently pick a winner (provisional 5.2).
6. Empty index → empty hits or degraded ingest/search errors; never invent passages.
7. Index writes only under `assistant/data/index/` (or configured assistant-owned path); never under `framework/` / `presentation/`.

## Eval fixtures (minimum excellent set)

| id | kind | expect |
|----|------|--------|
| `ret-known-practice` | retrieval | hit path family match |
| `gnd-covered` | grounding | `covered` + sources (all aspects supported) |
| `gnd-partial` | grounding | `partial` + non-empty `gaps` |
| `gnd-abstain-ood` | grounding | abstain |
| `gnd-abstain-general-ask` | grounding | abstain |
| `gnd-no-invent` | negative | no fabricated requirement claims |

Location: `assistant/docs/evaluation/` + `assistant/tests/evaluation/`.

**ADR-0001 / OQ 6.1–6.2:** confirm only after this minimum set passes with chosen defaults.

## Clarify locks (2026-11-27)

- Fusion: RRF equal weight v1
- Index root: `assistant/data/index/`
- Surface: ports + thin CLI
- ADR-0001 / OQ 6.1–6.2: only after minimum eval fixtures pass
- `covered` vs `partial`: all material aspects vs gaps listed

## Forbidden

Writes to `framework/`/`presentation/`; closing OQs without eval/ADR; shipping MCP/HTTP UI in this feature; claiming `covered` from a single weak hit.

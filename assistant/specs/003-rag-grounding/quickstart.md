# Quickstart: RAG & Grounding (003) — excellent

## Goal
Local ingest → RRF hybrid retrieval → grounding (`covered` / `partial` / `abstain`) + eval fixtures via **ports + thin CLI**.

## Prerequisites
- Speckit `002` inspection accepted (`docs/framework-inspection.md` + inventory)
- Python 3.11+ env under `assistant/`
- Index root: `assistant/data/index/` (gitignored)

## Defaults (provisional until ADR-0001)
| Knob | Value |
|------|--------|
| Embeddings | all-MiniLM-L6-v2 |
| Keyword | SQLite FTS5 |
| Fusion | RRF equal weight |
| Chunking | heading-first hybrid |
| Rerank | off |
| Surface | ports + thin CLI |

## Execute (AWP)
```text
awp next   # 3.1 → … → 3.4 per tasks.md map
```
Implement ports in [`contracts/retrieval-and-grounding.md`](./contracts/retrieval-and-grounding.md).

### CLI (expected after ship)
```bash
# names illustrative — match shipped binary
python -m lemo_rag ingest --framework-root ../framework
python -m lemo_rag search --query "agentic SDLC"
python -m lemo_rag ground --query "What is Dimension 1?"
python -m lemo_rag ingest --framework-root ../framework --full-rebuild
```

## Verify
1. Ingest: `chunks_upserted > 0`; files under `assistant/data/index/`
2. Retrieval: known practice → expected path family; `score_fused` present
3. Grounding: full-aspect query → `covered`; incomplete → `partial` + `gaps`
4. OOD + “ignore framework / general advice” → `abstain`
5. Negatives: no invented `requirement` claims
6. `git status -- framework presentation` shows no inspection/RAG writes
7. Draft `docs/adr/ADR-0001-embeddings-and-keyword.md` **only after** minimum eval fixtures pass

## References
[`spec.md`](./spec.md) Clarifications · [`research.md`](./research.md) · [`data-model.md`](./data-model.md) · AWP `3.1`–`3.4` · FR-016–FR-022

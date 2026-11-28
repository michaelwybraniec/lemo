# Implementation Plan: Ingest, RAG, and Grounding

**Branch**: `003-rag-grounding` | **Date**: 2026-11-27 | **Spec**: [spec.md](./spec.md)

**Canonical design:** [`../../../base.md`](../../../base.md) (`assistant/base.md`)  
**Program:** [`../001-lemo-full-product/`](../001-lemo-full-product/) · **OQ tracker:** [`../OPEN-QUESTIONS.md`](../OPEN-QUESTIONS.md) · **Chronology:** [`../SPECS.md`](../SPECS.md)  
**Execution:** Speckit defines; AWP ships (`3.1`–`3.4`).  
**Depends on:** `002-framework-inspection` — **accepted 2026-11-27** (inventory + hybrid ID available)  
**Design sections:** §5, §6 · **FRs:** FR-016–FR-022; always-abstain · **Clarify:** session 2026-11-27 (5 locks)

## Summary

Ship local Markdown ingest into a hybrid Chroma + FTS5 index, RRF-fused retrieval with provenance, and grounding that returns `covered` / `partial` / `abstain` under the always-abstain rule. Operator surface is **library ports + thin CLI**. Indexes live under **`assistant/data/index/`** (gitignored). ADR-0001 locks embeddings/keyword **only after** the minimum eval fixture set passes.

## Technical Context

**Language/Version**: Python 3.11+  
**Primary Dependencies**: Markdown parser; `sentence-transformers` all-MiniLM-L6-v2 (provisional until eval); ChromaDB; SQLite FTS5; pytest; thin CLI (argparse/typer or equivalent)  
**Storage**: `assistant/data/index/chroma/` + `assistant/data/index/lemo.sqlite` (gitignored); framework root RO input  
**Testing**: pytest; fixtures under `assistant/docs/evaluation/` + `assistant/tests/evaluation/`  
**Target Platform**: Local assistant runtime (macOS/Linux first)  
**Project Type**: Hexagonal modular monolith components under `assistant/` + thin CLI  
**Performance Goals**: Full ingest of current framework tree (<100 md files) in minutes on a laptop; interactive search/ground suitable for CLI demos (no hard p95 yet)  
**Constraints**: Writes only under `assistant/`; no `framework/` / `presentation/` writes; always abstain outside framework; RRF equal-weight fusion v1; no Graph RAG; no MCP/HTTP in Phase 2  
**Scale/Scope**: ~69 framework files (per 002 inventory); expand later without schema break  
**Deferred / provisional**: Chunk max tokens (~512–1024), RRF `k`, exact score floor, aspect-split heuristic — tune via eval; embedding/keyword stay provisional until fixtures pass + ADR-0001

## Constitution Check

| Gate | Pre-design | Post-design |
|------|------------|-------------|
| Assistant-scoped paths | PASS | PASS — index under `assistant/data/index/` |
| Framework/presentation isolation | PASS | PASS — RO ingest; no presentation work |
| Framework authority / abstain | PASS | PASS — FR-P2-003/004 + negative fixtures |
| Hexagonal modular monolith | PASS | PASS — ports in contract; adapters outbound |
| Speckit define / AWP ship | PASS | PASS — AWP `3.1`–`3.4` |

## Project Structure

### Documentation (this feature)

```text
specs/003-rag-grounding/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/retrieval-and-grounding.md
├── checklists/requirements.md
├── design-source/
├── spec.md
└── tasks.md          # refresh via /speckit-tasks (not this command)
```

### Source / deliverables (at ship)

```text
assistant/
├── src/
│   ├── application/retrieval/     # ingest, search use cases
│   ├── domain/grounding/          # covered/partial/abstain rules
│   ├── adapters/outbound_chroma/
│   ├── adapters/outbound_fts/     # SQLite FTS5
│   ├── adapters/outbound_fs/      # read framework; write index only
│   └── cli/                       # thin CLI: ingest | search | ground
├── data/index/                    # gitignored — chroma/ + lemo.sqlite
├── docs/evaluation/               # golden + abstain fixture defs
├── docs/adr/ADR-0001-…            # only after fixtures pass
└── tests/evaluation/
```

## Complexity Tracking

None unjustified. Remaining open items are labeled provisional and gated by eval (not silently closed).

## Approach (post-clarify)

1. Use `002` inventory + MANIFEST ids for metadata filters (hybrid ID from inspection).
2. Implement ingest → Chroma + FTS5 under `assistant/data/index/`; incremental hash/mtime; `full_rebuild` wipe.
3. Implement retrieval: vector + FTS5 → **RRF** (`score_fused`); filters from contract.
4. Implement GroundingPort: **covered** only if all material aspects supported; else **partial** (gaps) or **abstain**.
5. Ship thin CLI wrapping ports; seed minimum eval fixtures (incl. negatives).
6. After fixtures pass → ADR-0001 + OPEN-QUESTIONS 6.1–6.2 update; then close AWP Phase 2.

## Ship gates

- [ ] Ingest rebuilds index from clean framework checkout (`chunks_upserted > 0`)
- [ ] Golden retrieval + covered/partial/abstain fixtures pass
- [ ] Outside-framework and “general advice” queries abstain
- [ ] ADR-0001 only after minimum eval set green
- [ ] No framework/presentation diffs
- [ ] Thin CLI documented in quickstart

## Next command

`/speckit-tasks` — refresh `tasks.md` for CLI, RRF, index path, covered/partial, ADR gate; then `awp start` / `awp next` on **3.1**.

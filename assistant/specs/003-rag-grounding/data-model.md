# Data Model: RAG / Grounding (003) — excellent

Extends program [`../001-lemo-full-product/data-model.md`](../001-lemo-full-product/data-model.md).  
**Clarify locks:** index root `assistant/data/index/`; `score_fused` = RRF; covered = all material aspects.

## SourceFile

| Field | Type | Required | Notes |
|-------|------|----------|-------|
| path | string | yes | Relative to framework root |
| content_hash | string | yes | SHA-256 hex |
| mtime | string | no | ISO-8601 |
| byte_size | int | no | |
| framework_version | string | no | From MANIFEST / git describe |
| framework_commit | string | no | |
| official_or_local | enum | yes | `official` \| `locally_modified` \| `locally_added` (default `official` until detector) |
| last_ingested_at | string | yes | ISO-8601 |

## Chunk

| Field | Type | Required | Notes |
|-------|------|----------|-------|
| id | string | yes | Stable hash(path + heading_path + ordinal) |
| path | string | yes | |
| heading_path | string[] | yes | Ordered headings |
| parent_context | string | no | Parent title/summary |
| text | string | yes | |
| token_estimate | int | yes | |
| ordinal | int | yes | Order within file |
| manifest_id | string | no | From 002 / MANIFEST |
| kind | string | no | MANIFEST kind |
| domain_or_part | string | no | |
| content_type | string | no | overview/practice/template/… |
| embedding_model | string | yes | e.g. `all-MiniLM-L6-v2` |
| chroma_id | string | yes | |
| fts_rowid | int | no | |

## RetrievalHit

| Field | Type | Required | Notes |
|-------|------|----------|-------|
| chunk_id | string | yes | |
| text | string | yes | May truncate for prompt budget |
| score_vector | float | no | Channel score before fusion |
| score_keyword | float | no | Channel score before fusion |
| score_fused | float | yes | **RRF** score (equal weight v1) |
| path | string | yes | |
| heading_path | string[] | yes | |
| parent_context | string | no | |
| manifest_id | string | no | |
| official_or_local | enum | yes | |
| framework_version | string | no | |

## Claim

| Field | Type | Required | Notes |
|-------|------|----------|-------|
| text | string | yes | |
| kind | enum | yes | `requirement` \| `recommendation` \| `synthesis` |
| source_chunk_ids | string[] | yes if not abstain meta | Empty only for pure abstain reason text |

## GroundingResult

| Field | Type | Required | Notes |
|-------|------|----------|-------|
| status | enum | yes | `covered` \| `partial` \| `abstain` |
| claims | Claim[] | yes | May be empty on abstain |
| sources | RetrievalHit[] | yes | |
| gaps | string[] | if partial | Material aspects lacking support |
| abstain_reason | string | if abstain | |
| policy_version | string | yes | e.g. `grounding-v0` |

**Status rule:** `covered` iff every material aspect has supporting evidence; else `partial` (list `gaps`) or `abstain`.

## IngestReport

| Field | Type | Notes |
|-------|------|-------|
| files_seen | int | |
| files_changed | int | |
| chunks_upserted | int | |
| chunks_deleted | int | |
| errors | list | `{path, message}` |
| embedding_model | string | |
| index_root | string | e.g. `assistant/data/index` |
| duration_ms | int | |

## Stores

| Store | Holds | Path guidance |
|-------|-------|---------------|
| Filesystem | Authoritative Markdown | configured framework root (RO) |
| Index root | Chroma + FTS5 (gitignored) | **`assistant/data/index/`** |
| Chroma | embeddings + metadata | `assistant/data/index/chroma/` |
| SQLite | FTS5 + ingest_file cursor | `assistant/data/index/lemo.sqlite` |

## Indexes / constraints

- Unique `(path)` on ingest_file; unique `chunk.id`.
- Delete chunks for paths removed from tree on full reconcile / `full_rebuild`.
- Never store secrets in chunk text intentionally; scrubber optional later (`007`).
- Never write index blobs under `framework/` or `presentation/`.

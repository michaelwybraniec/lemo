"""Retrieval-domain models (003 data-model)."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any


@dataclass
class SourceFile:
    path: str
    content_hash: str
    official_or_local: str = "official"
    last_ingested_at: str = ""
    mtime: str | None = None
    byte_size: int | None = None
    framework_version: str | None = None
    framework_commit: str | None = None


@dataclass
class Chunk:
    id: str
    path: str
    heading_path: list[str]
    text: str
    token_estimate: int
    ordinal: int
    embedding_model: str
    chroma_id: str
    parent_context: str | None = None
    manifest_id: str | None = None
    kind: str | None = None
    domain_or_part: str | None = None
    content_type: str | None = None
    fts_rowid: int | None = None


@dataclass
class RetrievalHit:
    chunk_id: str
    text: str
    score_fused: float
    path: str
    heading_path: list[str]
    official_or_local: str = "official"
    score_vector: float | None = None
    score_keyword: float | None = None
    parent_context: str | None = None
    manifest_id: str | None = None
    framework_version: str | None = None

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class IngestReport:
    files_seen: int = 0
    files_changed: int = 0
    chunks_upserted: int = 0
    chunks_deleted: int = 0
    errors: list[dict[str, str]] = field(default_factory=list)
    embedding_model: str = ""
    index_root: str = ""
    duration_ms: int = 0

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

"""SQLite FTS5 + ingest cursor + embedding vectors (Phase 2 index)."""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path

from lemo.domain.retrieval.models import Chunk


class IndexStore:
    """Persists under assistant/data/index/lemo.sqlite (+ chroma/ placeholder)."""

    def __init__(self, index_root: str | Path) -> None:
        self.root = Path(index_root)
        self.root.mkdir(parents=True, exist_ok=True)
        (self.root / "chroma").mkdir(exist_ok=True)
        self.db_path = self.root / "lemo.sqlite"
        # MCP stdio may invoke tools on worker threads (SDK default).
        self.conn = sqlite3.connect(self.db_path, check_same_thread=False)
        self.conn.row_factory = sqlite3.Row
        self._init_schema()

    def _init_schema(self) -> None:
        c = self.conn
        c.executescript(
            """
            CREATE TABLE IF NOT EXISTS ingest_file (
              path TEXT PRIMARY KEY,
              content_hash TEXT NOT NULL,
              last_ingested_at TEXT NOT NULL,
              official_or_local TEXT NOT NULL DEFAULT 'official'
            );
            CREATE TABLE IF NOT EXISTS chunk (
              id TEXT PRIMARY KEY,
              path TEXT NOT NULL,
              heading_path TEXT NOT NULL,
              parent_context TEXT,
              text TEXT NOT NULL,
              token_estimate INTEGER NOT NULL,
              ordinal INTEGER NOT NULL,
              manifest_id TEXT,
              kind TEXT,
              embedding_model TEXT NOT NULL,
              chroma_id TEXT NOT NULL,
              embedding_json TEXT NOT NULL
            );
            CREATE VIRTUAL TABLE IF NOT EXISTS chunk_fts USING fts5(
              id UNINDEXED,
              path UNINDEXED,
              text
            );
            """
        )
        self.conn.commit()

    def wipe(self) -> None:
        self.conn.execute("DELETE FROM chunk")
        self.conn.execute("DELETE FROM ingest_file")
        self.conn.execute("DELETE FROM chunk_fts")
        self.conn.commit()

    def get_file_hash(self, path: str) -> str | None:
        row = self.conn.execute(
            "SELECT content_hash FROM ingest_file WHERE path=?", (path,)
        ).fetchone()
        return row["content_hash"] if row else None

    def upsert_file(self, path: str, content_hash: str, ingested_at: str) -> None:
        self.conn.execute(
            """
            INSERT INTO ingest_file(path, content_hash, last_ingested_at)
            VALUES(?,?,?)
            ON CONFLICT(path) DO UPDATE SET
              content_hash=excluded.content_hash,
              last_ingested_at=excluded.last_ingested_at
            """,
            (path, content_hash, ingested_at),
        )

    def delete_chunks_for_path(self, path: str) -> int:
        ids = [
            r["id"]
            for r in self.conn.execute("SELECT id FROM chunk WHERE path=?", (path,))
        ]
        cur = self.conn.execute("DELETE FROM chunk WHERE path=?", (path,))
        for cid in ids:
            self.conn.execute("DELETE FROM chunk_fts WHERE id=?", (cid,))
        return cur.rowcount

    def insert_chunk(self, chunk: Chunk, embedding: list[float]) -> None:
        self.conn.execute("DELETE FROM chunk_fts WHERE id=?", (chunk.id,))
        self.conn.execute(
            """
            INSERT OR REPLACE INTO chunk(
              id, path, heading_path, parent_context, text, token_estimate, ordinal,
              manifest_id, kind, embedding_model, chroma_id, embedding_json
            ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?)
            """,
            (
                chunk.id,
                chunk.path,
                json.dumps(chunk.heading_path),
                chunk.parent_context,
                chunk.text,
                chunk.token_estimate,
                chunk.ordinal,
                chunk.manifest_id,
                chunk.kind,
                chunk.embedding_model,
                chunk.chroma_id,
                json.dumps(embedding),
            ),
        )
        self.conn.execute(
            "INSERT INTO chunk_fts(id, path, text) VALUES (?,?,?)",
            (chunk.id, chunk.path, chunk.text),
        )

    def commit(self) -> None:
        self.conn.commit()

    def all_chunks_with_embeddings(self) -> list[sqlite3.Row]:
        return list(self.conn.execute("SELECT * FROM chunk"))

    def fts_search(self, query: str, limit: int = 20) -> list[sqlite3.Row]:
        tokens = [t for t in query.replace('"', " ").replace("'", " ").split() if len(t) > 1]
        if not tokens:
            return []
        # OR query for robustness
        match = " OR ".join(tokens)
        try:
            return list(
                self.conn.execute(
                    """
                    SELECT chunk.*, bm25(chunk_fts) AS rank
                    FROM chunk_fts
                    JOIN chunk ON chunk.id = chunk_fts.id
                    WHERE chunk_fts MATCH ?
                    ORDER BY rank
                    LIMIT ?
                    """,
                    (match, limit),
                )
            )
        except sqlite3.OperationalError:
            return []

    def chunk_count(self) -> int:
        row = self.conn.execute("SELECT COUNT(*) AS n FROM chunk").fetchone()
        return int(row["n"])

    def close(self) -> None:
        self.conn.close()

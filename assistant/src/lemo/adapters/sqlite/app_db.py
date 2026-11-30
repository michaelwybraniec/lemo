"""App/ops SQLite — assistant/data/lemo-app.sqlite (clarify split from framework index)."""

from __future__ import annotations

import sqlite3
from pathlib import Path

from lemo.application.retrieval.paths import ASSISTANT_ROOT

DEFAULT_APP_DB = ASSISTANT_ROOT / "data" / "lemo-app.sqlite"


class AppDatabase:
    def __init__(self, path: str | Path | None = None) -> None:
        self.path = Path(path) if path else DEFAULT_APP_DB
        self.path.parent.mkdir(parents=True, exist_ok=True)
        # MCP stdio may invoke tools on worker threads (SDK default).
        self.conn = sqlite3.connect(self.path, check_same_thread=False)
        self.conn.row_factory = sqlite3.Row
        self._init()

    def _init(self) -> None:
        self.conn.execute(
            """
            CREATE TABLE IF NOT EXISTS app_meta (
              key TEXT PRIMARY KEY,
              value TEXT NOT NULL
            )
            """
        )
        self.conn.commit()
        self.ensure_client_schema()

    def _ensure_column(self, table: str, column: str, typedef: str) -> None:
        cols = {
            r[1]
            for r in self.conn.execute(f"PRAGMA table_info({table})").fetchall()
        }
        if column not in cols:
            self.conn.execute(
                f"ALTER TABLE {table} ADD COLUMN {column} {typedef}"
            )

    def ensure_client_schema(self) -> None:
        """010 Client surface tables (additive IF NOT EXISTS)."""
        self.conn.execute(
            """
            CREATE TABLE IF NOT EXISTS client_sessions (
              id TEXT PRIMARY KEY,
              title TEXT NOT NULL,
              created_at TEXT NOT NULL,
              updated_at TEXT NOT NULL,
              situation TEXT,
              scope_state TEXT NOT NULL,
              scope_json TEXT,
              repo_path TEXT,
              presentation_level TEXT,
              status TEXT NOT NULL
            )
            """
        )
        self.conn.execute(
            """
            CREATE TABLE IF NOT EXISTS client_messages (
              id TEXT PRIMARY KEY,
              session_id TEXT NOT NULL,
              role TEXT NOT NULL,
              created_at TEXT NOT NULL,
              text TEXT NOT NULL,
              structured_json TEXT,
              coverage_status TEXT,
              FOREIGN KEY(session_id) REFERENCES client_sessions(id)
            )
            """
        )
        for col, typedef in (
            ("working_context_id", "TEXT"),
            ("confidential", "INTEGER NOT NULL DEFAULT 0"),
            ("notify_on_complete", "INTEGER NOT NULL DEFAULT 0"),
            ("journey_mode", "TEXT"),
        ):
            self._ensure_column("client_sessions", col, typedef)

        ddl = (
            """
            CREATE TABLE IF NOT EXISTS client_unknowns (
              id TEXT PRIMARY KEY,
              session_id TEXT NOT NULL,
              kind TEXT NOT NULL,
              text TEXT NOT NULL,
              status TEXT NOT NULL,
              user_note TEXT,
              source_turn_id TEXT,
              created_at TEXT NOT NULL,
              FOREIGN KEY(session_id) REFERENCES client_sessions(id)
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS working_contexts (
              id TEXT PRIMARY KEY,
              name TEXT NOT NULL,
              org_product_label TEXT,
              notes TEXT,
              default_repo_path TEXT,
              default_presentation_level TEXT,
              default_scope_hints_json TEXT,
              created_at TEXT NOT NULL,
              updated_at TEXT NOT NULL
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS client_journeys (
              id TEXT PRIMARY KEY,
              session_id TEXT NOT NULL,
              journey_key TEXT NOT NULL,
              step TEXT NOT NULL,
              status TEXT NOT NULL,
              updated_at TEXT NOT NULL,
              phase INTEGER,
              skip_flags_json TEXT,
              FOREIGN KEY(session_id) REFERENCES client_sessions(id)
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS client_drafts (
              id TEXT PRIMARY KEY,
              session_id TEXT,
              payload_json TEXT NOT NULL,
              updated_at TEXT NOT NULL
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS client_feedback (
              id TEXT PRIMARY KEY,
              session_id TEXT,
              message_id TEXT,
              rating TEXT NOT NULL,
              reason TEXT,
              created_at TEXT NOT NULL
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS egress_audit (
              id TEXT PRIMARY KEY,
              lane TEXT NOT NULL,
              action TEXT NOT NULL,
              scrubbed_detail TEXT,
              created_at TEXT NOT NULL
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS llm_profiles (
              id TEXT PRIMARY KEY,
              name TEXT NOT NULL,
              provider TEXT NOT NULL,
              model TEXT,
              base_url TEXT,
              api_key_encrypted TEXT,
              created_at TEXT NOT NULL,
              updated_at TEXT NOT NULL
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS llm_settings (
              key TEXT PRIMARY KEY,
              value TEXT NOT NULL
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS attachments (
              id TEXT PRIMARY KEY,
              session_id TEXT NOT NULL,
              filename TEXT NOT NULL,
              mime TEXT,
              path TEXT NOT NULL,
              label TEXT NOT NULL DEFAULT 'user_provided',
              created_at TEXT NOT NULL,
              FOREIGN KEY(session_id) REFERENCES client_sessions(id)
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS pins (
              id TEXT PRIMARY KEY,
              session_id TEXT NOT NULL,
              concept_ref TEXT NOT NULL,
              pinned INTEGER NOT NULL DEFAULT 1,
              created_at TEXT NOT NULL,
              FOREIGN KEY(session_id) REFERENCES client_sessions(id)
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS product_bindings (
              id TEXT PRIMARY KEY,
              session_id TEXT NOT NULL,
              product_name TEXT NOT NULL,
              repo_path TEXT,
              created_at TEXT NOT NULL,
              FOREIGN KEY(session_id) REFERENCES client_sessions(id)
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS setup_meta (
              key TEXT PRIMARY KEY,
              value TEXT NOT NULL
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS client_artefact_links (
              session_id TEXT NOT NULL,
              deliverable_id TEXT NOT NULL,
              type TEXT NOT NULL,
              markdown_path TEXT,
              created_at TEXT NOT NULL,
              PRIMARY KEY (session_id, deliverable_id)
            )
            """,
        )
        for stmt in ddl:
            self.conn.execute(stmt)
        # 011 additive columns for existing client_journeys tables
        for col, typedef in (
            ("phase", "INTEGER"),
            ("skip_flags_json", "TEXT"),
        ):
            self._ensure_column("client_journeys", col, typedef)
        self.conn.commit()

    def log_egress(
        self, *, lane: str, action: str, detail: str | None = None
    ) -> None:
        import uuid
        from datetime import datetime, timezone

        now = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
        self.conn.execute(
            """
            INSERT INTO egress_audit(id, lane, action, scrubbed_detail, created_at)
            VALUES (?,?,?,?,?)
            """,
            (str(uuid.uuid4()), lane, action, detail, now),
        )
        self.conn.commit()

    def set_meta(self, key: str, value: str) -> None:
        self.conn.execute(
            """
            INSERT INTO app_meta(key, value) VALUES(?,?)
            ON CONFLICT(key) DO UPDATE SET value=excluded.value
            """,
            (key, value),
        )
        self.conn.commit()

    def get_meta(self, key: str) -> str | None:
        row = self.conn.execute(
            "SELECT value FROM app_meta WHERE key=?", (key,)
        ).fetchone()
        return row["value"] if row else None

    def ok(self) -> bool:
        try:
            self.conn.execute("SELECT 1 FROM app_meta LIMIT 1")
            return True
        except sqlite3.Error:
            return False

    def close(self) -> None:
        self.conn.close()

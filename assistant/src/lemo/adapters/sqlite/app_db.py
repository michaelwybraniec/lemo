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

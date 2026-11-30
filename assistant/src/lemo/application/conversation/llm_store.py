"""LLM profile + lane settings (010 US40) — secrets never returned in list."""

from __future__ import annotations

import base64
import json
import uuid
from datetime import datetime, timezone
from typing import Any

from lemo.adapters.llm_http.client import default_llm_client
from lemo.adapters.sqlite.app_db import AppDatabase
from lemo.application.llm.port import LlmPort

LANES = frozenset({"cursor_host", "api_profile", "local_profile", "none"})

PRESETS = [
    {
        "id": "openai_compatible",
        "label": "OpenAI-compatible API",
        "provider": "openai_compatible",
    },
    {
        "id": "anthropic_compatible",
        "label": "Anthropic-compatible API",
        "provider": "anthropic_compatible",
    },
    {
        "id": "local_ollama",
        "label": "Local Ollama",
        "provider": "local",
        "default_base_url": "http://127.0.0.1:11434/v1",
    },
]


def _utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def _encode_secret(secret: str | None) -> str | None:
    if not secret:
        return None
    return base64.b64encode(secret.encode("utf-8")).decode("ascii")


def _decode_secret(blob: str | None) -> str | None:
    if not blob:
        return None
    try:
        return base64.b64decode(blob.encode("ascii")).decode("utf-8")
    except Exception:
        return None


class LlmSettingsStore:
    def __init__(
        self, app_db: AppDatabase, *, client: LlmPort | None = None
    ) -> None:
        self.db = app_db
        self.db.ensure_client_schema()
        self._client = client or default_llm_client()

    def get_lane(self) -> str:
        row = self.db.conn.execute(
            "SELECT value FROM llm_settings WHERE key='lane'"
        ).fetchone()
        lane = row["value"] if row else "none"
        return lane if lane in LANES else "none"

    def set_lane(self, lane: str) -> dict[str, Any]:
        if lane not in LANES:
            return {"code": "invalid_lane", "message": f"Unknown lane: {lane}"}
        self.db.conn.execute(
            """
            INSERT INTO llm_settings(key, value) VALUES('lane',?)
            ON CONFLICT(key) DO UPDATE SET value=excluded.value
            """,
            (lane,),
        )
        self.db.conn.commit()
        return {"lane": lane}

    def get_active_profile_id(self) -> str | None:
        row = self.db.conn.execute(
            "SELECT value FROM llm_settings WHERE key='active_profile_id'"
        ).fetchone()
        return row["value"] if row else None

    def set_active_profile(self, profile_id: str | None) -> dict[str, Any]:
        val = profile_id or ""
        self.db.conn.execute(
            """
            INSERT INTO llm_settings(key, value) VALUES('active_profile_id',?)
            ON CONFLICT(key) DO UPDATE SET value=excluded.value
            """,
            (val,),
        )
        self.db.conn.commit()
        return {"active_profile_id": profile_id}

    def list_profiles(self) -> list[dict[str, Any]]:
        rows = self.db.conn.execute(
            """
            SELECT id, name, provider, model, base_url, api_key_encrypted,
                   created_at, updated_at
            FROM llm_profiles ORDER BY name
            """
        ).fetchall()
        out: list[dict[str, Any]] = []
        for r in rows:
            d = dict(r)
            d.pop("api_key_encrypted", None)
            d["key_present"] = bool(r["api_key_encrypted"])
            out.append(d)
        return out

    def get_profile(self, profile_id: str, *, include_secret: bool = False) -> dict[str, Any] | None:
        row = self.db.conn.execute(
            "SELECT * FROM llm_profiles WHERE id=?", (profile_id,)
        ).fetchone()
        if not row:
            return None
        d = dict(row)
        enc = d.pop("api_key_encrypted", None)
        d["key_present"] = bool(enc)
        if include_secret:
            d["api_key"] = _decode_secret(enc)
        return d

    def create_profile(
        self,
        *,
        name: str,
        provider: str,
        model: str | None = None,
        base_url: str | None = None,
        api_key: str | None = None,
    ) -> dict[str, Any]:
        pid = str(uuid.uuid4())
        now = _utc_now()
        self.db.conn.execute(
            """
            INSERT INTO llm_profiles(
              id, name, provider, model, base_url, api_key_encrypted,
              created_at, updated_at
            ) VALUES (?,?,?,?,?,?,?,?)
            """,
            (
                pid,
                name,
                provider,
                model,
                base_url,
                _encode_secret(api_key),
                now,
                now,
            ),
        )
        self.db.conn.commit()
        return self.get_profile(pid) or {"id": pid, "name": name}

    def update_profile(
        self, profile_id: str, fields: dict[str, Any]
    ) -> dict[str, Any] | None:
        raw = self.db.conn.execute(
            "SELECT * FROM llm_profiles WHERE id=?", (profile_id,)
        ).fetchone()
        if raw is None:
            return None
        row = dict(raw)
        now = _utc_now()
        name = fields.get("name", row["name"])
        provider = fields.get("provider", row["provider"])
        model = fields.get("model", row.get("model"))
        base_url = fields.get("base_url", row.get("base_url"))
        enc = row.get("api_key_encrypted")
        if "api_key" in fields:
            enc = _encode_secret(
                fields["api_key"] if fields["api_key"] else None
            )
        self.db.conn.execute(
            """
            UPDATE llm_profiles
            SET name=?, provider=?, model=?, base_url=?, api_key_encrypted=?, updated_at=?
            WHERE id=?
            """,
            (name, provider, model, base_url, enc, now, profile_id),
        )
        self.db.conn.commit()
        return self.get_profile(profile_id)

    def delete_profile(self, profile_id: str) -> bool:
        cur = self.db.conn.execute(
            "DELETE FROM llm_profiles WHERE id=?", (profile_id,)
        )
        self.db.conn.commit()
        return cur.rowcount > 0

    def test_profile(self, profile_id: str) -> dict[str, Any]:
        prof = self.get_profile(profile_id, include_secret=True)
        if prof is None:
            return {"ok": False, "code": "not_found", "message": "Profile not found"}
        base_url = (prof.get("base_url") or "").strip()
        lane = self.get_lane()
        if not base_url:
            self.db.log_egress(
                lane=lane,
                action="llm_connection_test",
                detail=f"profile={profile_id} provider={prof.get('provider')} no_base_url",
            )
            return {
                "ok": True,
                "message": "Profile saved; set base_url to run a live test",
                "deferred": True,
            }
        model = prof.get("model") or "gpt-4o-mini"
        try:
            reply = self._client.chat_completion(
                messages=[{"role": "user", "content": "Reply with OK only."}],
                model=str(model),
                base_url=base_url,
                api_key=prof.get("api_key"),
                max_tokens=16,
            )
            self.db.log_egress(
                lane=lane,
                action="llm_connection_test",
                detail=(
                    f"profile={profile_id} model={model} "
                    f"reply_len={len(reply)} chars (prompt not logged)"
                ),
            )
            return {"ok": True, "message": reply[:120], "live": True}
        except Exception as exc:
            self.db.log_egress(
                lane=lane,
                action="llm_connection_test",
                detail=f"profile={profile_id} error={type(exc).__name__}",
            )
            return {
                "ok": False,
                "code": "llm_test_failed",
                "message": str(exc)[:240],
            }

    def polish_grounded_prose(self, prose: str, *, session_id: str) -> str:
        """Light stylistic polish — never changes grounding status or abstain."""
        pid = self.get_active_profile_id()
        if not pid:
            return prose
        prof = self.get_profile(pid, include_secret=True)
        if prof is None:
            return prose
        base_url = (prof.get("base_url") or "").strip()
        if not base_url:
            return prose
        model = prof.get("model") or "gpt-4o-mini"
        lane = self.get_lane()
        system = (
            "You polish Lemo framework-grounded answers for clarity only. "
            "Do not add facts, advice, or claims beyond the input. "
            "If the input refuses or abstains, return it unchanged."
        )
        try:
            polished = self._client.chat_completion(
                messages=[
                    {"role": "system", "content": system},
                    {
                        "role": "user",
                        "content": f"Polish this grounded answer:\n\n{prose[:12000]}",
                    },
                ],
                model=str(model),
                base_url=base_url,
                api_key=prof.get("api_key"),
                max_tokens=2048,
            )
            self.db.log_egress(
                lane=lane,
                action="llm_prose_polish",
                detail=(
                    f"session={session_id} profile={pid} "
                    f"in_len={len(prose)} out_len={len(polished)} "
                    "(full prompt not logged)"
                ),
            )
            if "can't ground" in prose.lower() and "can't" not in polished.lower():
                return prose
            return polished
        except Exception:
            self.db.log_egress(
                lane=lane,
                action="llm_prose_polish",
                detail=f"session={session_id} profile={pid} error=polish_failed",
            )
            return prose

    def paste_config(self, document: str) -> dict[str, Any]:
        """Best-effort parse pasted JSON/YAML-ish config."""
        doc = (document or "").strip()
        data: dict[str, Any] = {}
        if doc.startswith("{"):
            try:
                data = json.loads(doc)
            except json.JSONDecodeError:
                return {"code": "invalid_config", "message": "Could not parse JSON"}
        name = str(data.get("name") or data.get("profile") or "Pasted profile")
        provider = str(data.get("provider") or "openai_compatible")
        prof = self.create_profile(
            name=name,
            provider=provider,
            model=data.get("model"),
            base_url=data.get("base_url") or data.get("baseUrl"),
            api_key=data.get("api_key") or data.get("apiKey"),
        )
        return {"profile": prof}

    def export_profile(
        self, profile_id: str, *, include_secret: bool = False
    ) -> dict[str, Any] | None:
        prof = self.get_profile(profile_id, include_secret=include_secret)
        if prof is None:
            return None
        out = {
            "name": prof["name"],
            "provider": prof["provider"],
            "model": prof.get("model"),
            "base_url": prof.get("base_url"),
        }
        if include_secret and prof.get("api_key"):
            out["api_key"] = prof["api_key"]
        else:
            out["api_key"] = "[redacted]" if prof.get("key_present") else None
        return out

    def llm_configured(self) -> bool:
        lane = self.get_lane()
        if lane == "cursor_host":
            return True
        if lane in ("api_profile", "local_profile"):
            return bool(self.get_active_profile_id())
        return False

    def presets(self) -> list[dict[str, Any]]:
        return list(PRESETS)

    def template_body(self, preset: str) -> dict[str, Any]:
        for p in PRESETS:
            if p["id"] == preset:
                return {
                    "preset": preset,
                    "template": json.dumps(
                        {
                            "name": f"My {p['label']}",
                            "provider": p["provider"],
                            "model": "model-id",
                            "base_url": p.get("default_base_url"),
                            "api_key": "",
                        },
                        indent=2,
                    ),
                }
        return {"code": "not_found", "message": f"Unknown preset: {preset}"}

    def cursor_snippet(self) -> dict[str, str]:
        return {
            "snippet": (
                '{\n  "mcpServers": {\n    "lemo": {\n'
                '      "command": "assistant/.venv/bin/lemo-mcp",\n'
                '      "env": { "LEMO_FRAMEWORK_PATH": "framework" }\n'
                "    }\n  }\n}"
            ),
            "note": "Paste into Cursor MCP settings; no cookie SSO.",
        }
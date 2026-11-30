"""ConversationService — sessions, turns, scope, memory (010)."""

from __future__ import annotations

import json
import re
import uuid
from datetime import datetime, timezone
from typing import Any

from lemo.adapters.sqlite.app_db import AppDatabase
from lemo.application.conversation.journey_steps import (  # noqa: F401 — re-export JOURNEY_*
    CONFIRMED_SCOPE_STATES,
    JOURNEY_CATALOGUE,
    JOURNEY_STEPS,
    enrich_catalogue,
    phase_from_journey_key,
    step_payload,
)
from lemo.application.conversation.ood_guard import apply_client_grounding_guard
from lemo.application.conversation.scope import build_scope_proposal, infer_scope_areas
from lemo.application.conversation.unknowns_sanitize import (
    abstain_unknown_text,
    is_debris_unknown,
    sanitize_gap_text,
)
from lemo.application.explain import ExplainService
from lemo.application.repo_evidence.url_detect import detect_remote_repo_url
from lemo.application.skills.tool_allowlist import ALLOWED_TOOL_IDS
from lemo.domain.grounding.models import GroundingResult

PRESENTATION_LEVELS = frozenset(
    {"executive", "practice", "diagram", "checklist", "working_document"}
)


class JourneyAdvanceBlockedError(ValueError):
    """Advance refused because the current journey step exit criteria are unmet."""

    def __init__(self, code: str, message: str, *, step: str) -> None:
        super().__init__(message)
        self.code = code
        self.step = step


class ScopeUnconfirmedError(JourneyAdvanceBlockedError):
    """Advance past journey scope without Accept/Narrow/Broaden or labelled skip."""

    def __init__(self, message: str = "Confirm or skip scope before advancing") -> None:
        super().__init__("scope_unconfirmed", message, step="scope")


def _utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def reshape_prose_for_presentation(
    result: GroundingResult, *, presentation_level: str | None
) -> str:
    """Apply SC-012 depth/format; abstain wording is never reshaped or expanded."""
    base = format_grounded_prose(result)
    if result.status == "abstain":
        return base
    if not presentation_level or presentation_level == "practice":
        return base

    claims = [(c.text or "").strip() for c in result.claims if (c.text or "").strip()]

    if presentation_level == "executive":
        if not claims:
            return base
        lines = ["Executive summary", ""]
        for c in claims[:6]:
            lines.append(f"- {c}")
        if result.gaps:
            lines.extend(["", "Open gaps", ""])
            for g in result.gaps[:5]:
                lines.append(f"- {g}")
        return "\n".join(lines)

    if presentation_level == "diagram":
        if not claims:
            return base
        outline = [base, "", "Diagram outline (Mermaid)", "", "```mermaid", "flowchart TD"]
        for i, c in enumerate(claims[:8], start=1):
            label = c[:72].replace('"', "'").replace("\n", " ")
            outline.append(f'  n{i}["{label}"]')
        for i in range(1, min(len(claims), 8)):
            outline.append(f"  n{i} --> n{i + 1}")
        outline.append("```")
        return "\n".join(outline)

    if presentation_level == "checklist":
        if not claims and not result.gaps:
            return base
        lines = ["Checklist", ""]
        n = 0
        for c in claims:
            n += 1
            lines.append(f"{n}. {c}")
        if result.gaps:
            lines.append("")
            lines.append("Gaps to close")
            lines.append("")
            for g in result.gaps:
                n += 1
                lines.append(f"{n}. {g}")
        return "\n".join(lines)

    if presentation_level == "working_document":
        sections = ["Working document", ""]
        if claims:
            sections.extend(["## Grounded claims", ""])
            for c in claims:
                sections.append(c)
                sections.append("")
        if result.sources:
            sections.extend(["## Framework passages", ""])
            for s in result.sources[:12]:
                excerpt = (s.text or "")[:240]
                sections.append(f"- `{s.path}`")
                if excerpt:
                    sections.append(f"  {excerpt}")
                sections.append("")
        if result.gaps:
            sections.extend(["## Open gaps", ""])
            for g in result.gaps:
                sections.append(f"- {g}")
            sections.append("")
        if len(sections) <= 2:
            return base
        return "\n".join(sections).strip()

    return base


def format_grounded_prose(result: GroundingResult) -> str:
    """Human-readable reply — never raw tool JSON as primary content."""
    if result.status == "abstain":
        reason = result.abstain_reason or (
            "Not enough framework coverage to answer confidently."
        )
        return f"I can't ground a confident answer yet.\n\n{reason}"

    parts: list[str] = []
    for claim in result.claims:
        text = (claim.text or "").strip()
        if text:
            parts.append(text)

    if not parts and result.sources:
        snippets = []
        for s in result.sources[:3]:
            snip = (getattr(s, "text", None) or getattr(s, "snippet", None) or "").strip()
            if snip:
                snippets.append(snip[:400])
        if snippets:
            parts.append("\n\n".join(snippets))

    if not parts:
        parts.append(
            "Partial coverage from the framework index — open citations for passages."
        )

    if result.gaps:
        parts.append("Open gaps: " + "; ".join(result.gaps))

    header = {
        "covered": "Covered by the framework:",
        "partial": "Partial coverage:",
    }.get(result.status, "")
    body = "\n\n".join(parts)
    return f"{header}\n\n{body}" if header else body


def grounded_view(result: GroundingResult, *, presentation_level: str | None) -> dict[str, Any]:
    payload = result.to_dict()
    payload["presentation_level"] = presentation_level
    payload["prose"] = reshape_prose_for_presentation(
        result, presentation_level=presentation_level
    )
    citations: list[dict[str, Any]] = []
    for s in result.sources:
        citations.append(
            {
                "chunk_id": s.chunk_id,
                "path": s.path,
                "heading_path": list(s.heading_path or []),
                "excerpt": (s.text or "")[:280],
                "official_or_local": s.official_or_local,
                "score": s.score_fused,
            }
        )
    payload["citations"] = citations
    return payload


class ConversationService:
    def __init__(
        self,
        app_db: AppDatabase,
        *,
        explain: ExplainService | None = None,
        capabilities: Any = None,
        health: Any = None,
        llm: Any = None,
    ) -> None:
        self.app_db = app_db
        self.explain = explain
        self.capabilities = capabilities
        self.health = health
        self.llm = llm
        self.app_db.ensure_client_schema()

    def _session_row(self, session_id: str) -> dict[str, Any] | None:
        row = self.app_db.conn.execute(
            "SELECT * FROM client_sessions WHERE id=?", (session_id,)
        ).fetchone()
        return dict(row) if row else None

    def create_session(
        self,
        *,
        title: str | None = None,
        situation: str | None = None,
        working_context_id: str | None = None,
    ) -> dict[str, Any]:
        sid = str(uuid.uuid4())
        now = _utc_now()
        t = title or "New situation"
        pres = None
        repo = None
        if working_context_id:
            wc = self.get_working_context(working_context_id)
            if wc:
                pres = wc.get("default_presentation_level")
                repo = wc.get("default_repo_path")
        self.app_db.conn.execute(
            """
            INSERT INTO client_sessions(
              id, title, created_at, updated_at, situation, scope_state,
              scope_json, repo_path, presentation_level, status,
              working_context_id
            ) VALUES (?,?,?,?,?,?,?,?,?,?,?)
            """,
            (
                sid,
                t,
                now,
                now,
                situation,
                "none",
                None,
                repo,
                pres,
                "active",
                working_context_id,
            ),
        )
        self.app_db.conn.commit()
        return {"id": sid, "title": t, "created_at": now, "scope_state": "none"}

    def list_sessions(self, *, limit: int = 50) -> list[dict[str, Any]]:
        rows = self.app_db.conn.execute(
            """
            SELECT id, title, updated_at, scope_state, status
            FROM client_sessions
            ORDER BY updated_at DESC
            LIMIT ?
            """,
            (limit,),
        ).fetchall()
        return [dict(r) for r in rows]

    def get_session(self, session_id: str) -> dict[str, Any] | None:
        row = self._session_row(session_id)
        if row is None:
            return None
        return {
            k: row[k]
            for k in (
                "id",
                "title",
                "created_at",
                "updated_at",
                "situation",
                "scope_state",
                "presentation_level",
                "status",
                "repo_path",
                "working_context_id",
                "confidential",
                "notify_on_complete",
            )
            if k in row
        }

    def list_messages(self, session_id: str) -> list[dict[str, Any]]:
        rows = self.app_db.conn.execute(
            """
            SELECT id, role, created_at, text, coverage_status, structured_json
            FROM client_messages
            WHERE session_id=?
            ORDER BY created_at ASC
            """,
            (session_id,),
        ).fetchall()
        out: list[dict[str, Any]] = []
        for r in rows:
            item = dict(r)
            raw = item.pop("structured_json", None)
            if raw:
                try:
                    item["structured"] = json.loads(raw)
                except json.JSONDecodeError:
                    item["structured"] = None
            else:
                item["structured"] = None
            out.append(item)
        return out

    def _insert_message(
        self,
        *,
        session_id: str,
        role: str,
        text: str,
        coverage_status: str | None = None,
        structured: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        mid = str(uuid.uuid4())
        now = _utc_now()
        self.app_db.conn.execute(
            """
            INSERT INTO client_messages(
              id, session_id, role, created_at, text, structured_json, coverage_status
            ) VALUES (?,?,?,?,?,?,?)
            """,
            (
                mid,
                session_id,
                role,
                now,
                text,
                json.dumps(structured) if structured else None,
                coverage_status,
            ),
        )
        return {
            "id": mid,
            "role": role,
            "created_at": now,
            "text": text,
            "coverage_status": coverage_status,
            "structured": structured,
        }

    def _load_scope_json(self, session_id: str) -> dict[str, Any] | None:
        row = self._session_row(session_id)
        if not row or not row.get("scope_json"):
            return None
        try:
            return json.loads(row["scope_json"])
        except json.JSONDecodeError:
            return None

    def _maybe_propose_scope(self, session_id: str, situation: str) -> dict[str, Any] | None:
        row = self._session_row(session_id)
        if row is None:
            return None
        if row["scope_state"] not in ("none", "proposed"):
            return self._load_scope_json(session_id)
        proposal = build_scope_proposal(situation, state="proposed")
        now = _utc_now()
        self.app_db.conn.execute(
            """
            UPDATE client_sessions
            SET scope_state=?, scope_json=?, updated_at=?
            WHERE id=?
            """,
            ("proposed", json.dumps(proposal), now, session_id),
        )
        return proposal

    @staticmethod
    def _cap_scope_areas(areas: list[dict[str, Any]]) -> list[dict[str, Any]]:
        dims = [a for a in areas if a.get("kind") == "dimension"][:3]
        phases = [a for a in areas if a.get("kind") == "phase"][:2]
        other = [
            a
            for a in areas
            if a.get("kind") not in ("dimension", "phase")
        ][:2]
        capped = dims + phases + other
        return capped or areas[:1]

    def apply_scope(
        self, session_id: str, action: str, note: str | None = None
    ) -> dict[str, Any]:
        row = self._session_row(session_id)
        if row is None:
            raise KeyError("session_not_found")
        action = (action or "").strip().lower()
        # propose = map/journey soft-confirm path (FR-032): expand proposal, do not accept yet
        if action not in ("accept", "narrow", "broaden", "propose"):
            raise ValueError("invalid_scope_action")
        situation = row.get("situation") or ""
        current = self._load_scope_json(session_id) or build_scope_proposal(situation)
        if action == "accept":
            new_state = "accepted"
            current["areas"] = self._cap_scope_areas(list(current.get("areas") or []))
            current["state"] = "accepted"
        elif action == "narrow":
            new_state = "narrowed"
            areas = current.get("areas") or []
            current["areas"] = areas[: max(1, len(areas) - 1)]
            current["state"] = "narrowed"
            if note:
                current["rationale"] = note
        elif action == "propose":
            new_state = "proposed"
            extra = infer_scope_areas(note or situation)
            merged = {a["id"]: a for a in current.get("areas") or []}
            for a in extra:
                merged.setdefault(a["id"], a)
            current["areas"] = self._cap_scope_areas(list(merged.values()))
            current["state"] = "proposed"
            current["rationale"] = (
                note
                or "Map/journey proposed additional scope. Confirm or adjust before deep generate."
            )
            current["confirm_options"] = ["accept", "narrow", "broaden"]
        else:
            new_state = "broadened"
            extra = infer_scope_areas(note or situation)
            merged = {a["id"]: a for a in current.get("areas") or []}
            for a in extra:
                merged.setdefault(a["id"], a)
            current["areas"] = self._cap_scope_areas(list(merged.values()))
            current["state"] = "broadened"
            if note:
                current["rationale"] = note
        now = _utc_now()
        self.app_db.conn.execute(
            """
            UPDATE client_sessions SET scope_state=?, scope_json=?, updated_at=? WHERE id=?
            """,
            (new_state, json.dumps(current), now, session_id),
        )
        self.app_db.conn.commit()
        return {"scope_state": new_state, "scope_proposal": current}

    def set_presentation_level(self, session_id: str, level: str | None) -> dict[str, Any]:
        if level is not None and level not in PRESENTATION_LEVELS:
            raise ValueError("invalid_presentation_level")
        row = self._session_row(session_id)
        if row is None:
            raise KeyError("session_not_found")
        now = _utc_now()
        self.app_db.conn.execute(
            "UPDATE client_sessions SET presentation_level=?, updated_at=? WHERE id=?",
            (level, now, session_id),
        )
        self.app_db.conn.commit()
        return {"presentation_level": level}

    def add_turn(
        self,
        session_id: str,
        text: str,
        *,
        presentation_level: str | None = None,
    ) -> dict[str, Any]:
        session = self.get_session(session_id)
        if session is None:
            raise KeyError("session_not_found")
        body = (text or "").strip()
        if not body:
            raise ValueError("empty_message")

        if presentation_level:
            self.set_presentation_level(session_id, presentation_level)
        elif session.get("presentation_level"):
            presentation_level = session["presentation_level"]

        user_msg = self._insert_message(session_id=session_id, role="user", text=body)
        title = body[:72] + ("…" if len(body) > 72 else "")
        now = _utc_now()
        self.app_db.conn.execute(
            """
            UPDATE client_sessions
            SET situation=?, title=?, updated_at=?
            WHERE id=?
            """,
            (body, title, now, session_id),
        )

        scope_proposal = self._maybe_propose_scope(session_id, body)

        grounded: dict[str, Any] | None = None
        refuse: dict[str, Any] | None = None
        skills: list[Any] = []

        if self.explain is None:
            assistant_text = (
                "Explain service is not wired. Re-open Client after a full restart."
            )
            coverage = "abstain"
            structured: dict[str, Any] = {"status": "abstain", "code": "explain_missing"}
        else:
            result = self.explain.explain(body)
            result = apply_client_grounding_guard(body, result)
            grounded = grounded_view(result, presentation_level=presentation_level)
            payload = result.to_dict()
            if result.status == "abstain":
                payload["code"] = "abstain"
                self._ensure_unknown_from_abstain(
                    session_id,
                    body,
                    user_msg["id"],
                    abstain_reason=result.abstain_reason,
                )
            elif result.status == "partial" and result.gaps:
                for gap in result.gaps:
                    self._ensure_unknown_from_gap(
                        session_id, str(gap), user_msg["id"]
                    )
            elif not result.sources and result.status != "covered":
                payload["code"] = "index_empty"
            assistant_text = reshape_prose_for_presentation(
                result, presentation_level=presentation_level
            )
            assistant_text = self._maybe_polish_prose(
                assistant_text, result, session_id=session_id
            )
            if grounded is not None:
                grounded["prose"] = assistant_text
            coverage = result.status
            structured = payload

        asst_msg = self._insert_message(
            session_id=session_id,
            role="assistant",
            text=assistant_text,
            coverage_status=coverage,
            structured=structured,
        )
        self.app_db.conn.commit()
        return {
            "session_id": session_id,
            "user": user_msg,
            "assistant": asst_msg,
            "message": asst_msg,
            "coverage_status": coverage,
            "scope_proposal": scope_proposal,
            "grounded": grounded,
            "skills": skills,
            "artefact": None,
            "refuse": refuse,
        }

    def _maybe_polish_prose(
        self, prose: str, result: GroundingResult, *, session_id: str
    ) -> str:
        if result.status == "abstain":
            return prose
        llm = self.llm
        if llm is None:
            return prose
        lane = llm.get_lane()
        if lane not in ("api_profile", "local_profile"):
            return prose
        if not llm.get_active_profile_id():
            return prose
        try:
            return llm.polish_grounded_prose(prose, session_id=session_id)
        except Exception:
            return prose

    def _ensure_unknown_row(
        self,
        session_id: str,
        text: str,
        *,
        kind: str,
        turn_id: str,
    ) -> None:
        snippet = (text or "").strip()[:200]
        if not snippet or is_debris_unknown(snippet):
            return
        existing = self.app_db.conn.execute(
            """
            SELECT id FROM client_unknowns
            WHERE session_id=? AND text=? AND status='open' LIMIT 1
            """,
            (session_id, snippet),
        ).fetchone()
        if existing:
            return
        uid = str(uuid.uuid4())
        self.app_db.conn.execute(
            """
            INSERT INTO client_unknowns(
              id, session_id, kind, text, status, user_note, source_turn_id, created_at
            ) VALUES (?,?,?,?,?,?,?,?)
            """,
            (uid, session_id, kind, snippet, "open", None, turn_id, _utc_now()),
        )

    def _ensure_unknown_from_abstain(
        self,
        session_id: str,
        text: str,
        turn_id: str,
        *,
        abstain_reason: str | None = None,
    ) -> None:
        # US11: framework-cannot-answer item — never dump the raw situation/prompt.
        label = abstain_unknown_text(text, abstain_reason)
        if not label:
            return
        self._ensure_unknown_row(
            session_id, label, kind="abstain", turn_id=turn_id
        )

    def _ensure_unknown_from_gap(
        self, session_id: str, gap: str, turn_id: str
    ) -> None:
        cleaned = sanitize_gap_text(gap)
        if not cleaned:
            return
        self._ensure_unknown_row(
            session_id, cleaned, kind="gap", turn_id=turn_id
        )

    def memory_snapshot(self, session_id: str) -> dict[str, Any]:
        row = self._session_row(session_id)
        if row is None:
            raise KeyError("session_not_found")
        scope = self._load_scope_json(session_id)
        msgs = self.list_messages(session_id)
        last_cov = None
        for m in reversed(msgs):
            if m.get("coverage_status"):
                last_cov = m["coverage_status"]
                break
        evidence = "unbound"
        if row.get("repo_path"):
            evidence = f"accepted:{row['repo_path']}"
        wc_name = None
        if row.get("working_context_id"):
            wc = self.get_working_context(row["working_context_id"])
            wc_name = wc.get("name") if wc else None
        fw_version = "unknown"
        if self.health is not None:
            try:
                fw_version = str(getattr(self.health, "framework_path", "unknown"))
            except Exception:
                pass
        artefact_id = None
        link = self.app_db.conn.execute(
            """
            SELECT deliverable_id FROM client_artefact_links
            WHERE session_id=? ORDER BY created_at DESC LIMIT 1
            """,
            (session_id,),
        ).fetchone()
        if link:
            artefact_id = link["deliverable_id"]
        caps: list[str] = []
        if self.capabilities is not None:
            try:
                caps = [c.id for c in self.capabilities.list_enabled()]
            except Exception:
                pass
        return {
            "scope_state": row.get("scope_state"),
            "scope_summary": scope,
            "last_coverage_status": last_cov,
            "evidence_binding": evidence,
            "framework_version": fw_version,
            "local_mod_caution": False,
            "presentation_level": row.get("presentation_level"),
            "last_artefact_id": artefact_id,
            "working_context_id": row.get("working_context_id"),
            "working_context_name": wc_name,
            "capabilities_summary": caps,
        }

    def split_view(self, session_id: str) -> dict[str, Any]:
        msgs = self.list_messages(session_id)
        framework_says: list[dict[str, Any]] = []
        product_shows: list[dict[str, Any]] = []
        unknown_refs: list[dict[str, Any]] = []
        for m in reversed(msgs):
            if m.get("role") != "assistant":
                continue
            st = m.get("structured") or {}
            if st.get("claims"):
                cites = [
                    {
                        "path": s.get("path"),
                        "excerpt": (s.get("text") or s.get("snippet") or "")[:200],
                    }
                    for s in st.get("sources") or []
                ]
                framework_says.append(
                    {"text": m.get("text", "")[:500], "citations": cites}
                )
            break
        row = self._session_row(session_id)
        if row and row.get("repo_path"):
            product_shows.append(
                {
                    "text": "Local repo path bound for product evidence.",
                    "evidence_paths": [row["repo_path"]],
                    "kind": "repo_bind",
                }
            )
        # Product bindings (named local products — never framework doctrine)
        binds = self.app_db.conn.execute(
            "SELECT product_name, repo_path FROM product_bindings WHERE session_id=?",
            (session_id,),
        ).fetchall()
        for b in binds:
            product_shows.append(
                {
                    "text": f"Product bind: {b['product_name']}",
                    "evidence_paths": [b["repo_path"]] if b["repo_path"] else [],
                    "kind": "product_bind",
                    "label": "product",
                }
            )
        # Latest gap deliverable JSON when linked (product vs framework split)
        link = self.app_db.conn.execute(
            """
            SELECT deliverable_id, markdown_path FROM client_artefact_links
            WHERE session_id=? ORDER BY created_at DESC LIMIT 1
            """,
            (session_id,),
        ).fetchone()
        if link:
            try:
                from lemo.application.retrieval.paths import ASSISTANT_ROOT
                from pathlib import Path

                candidates: list[Path] = []
                did = link["deliverable_id"]
                md = link.get("markdown_path")
                if md:
                    mp = ASSISTANT_ROOT / md if not Path(md).is_absolute() else Path(md)
                    candidates.append(mp.with_suffix(".json"))
                    candidates.append(mp.parent / f"{did}.json")
                candidates.append(ASSISTANT_ROOT / "outputs" / "gap_analysis" / f"{did}.json")
                for jp in candidates:
                    if jp.is_file():
                        data = json.loads(jp.read_text(encoding="utf-8"))
                        body = data.get("body") if isinstance(data.get("body"), dict) else data
                        for item in body.get("product_shows") or body.get("product") or []:
                            if isinstance(item, dict):
                                product_shows.append(
                                    {
                                        "text": item.get("text")
                                        or item.get("summary")
                                        or str(item)[:300],
                                        "evidence_paths": item.get("evidence_paths") or [],
                                        "kind": "gap_product",
                                        "label": "product",
                                    }
                                )
                            elif isinstance(item, str):
                                product_shows.append(
                                    {
                                        "text": item[:300],
                                        "kind": "gap_product",
                                        "label": "product",
                                    }
                                )
                        for item in body.get("unknown") or body.get("unknowns") or []:
                            if isinstance(item, dict):
                                unknown_refs.append(item)
                            elif isinstance(item, str):
                                unknown_refs.append(
                                    {
                                        "id": "gap-unknown",
                                        "text": item,
                                        "status": "open",
                                    }
                                )
                        break
            except Exception:
                pass
        for u in self.list_unknowns(session_id):
            if u.get("status") == "open":
                unknown_refs.append(u)
        return {
            "framework_says": framework_says,
            "product_shows": product_shows,
            "unknown": unknown_refs,
        }

    def list_unknowns(self, session_id: str) -> list[dict[str, Any]]:
        rows = self.app_db.conn.execute(
            """
            SELECT id, kind, text, status, user_note, source_turn_id, created_at
            FROM client_unknowns WHERE session_id=? ORDER BY created_at DESC
            """,
            (session_id,),
        ).fetchall()
        out: list[dict[str, Any]] = []
        for r in rows:
            item = dict(r)
            # Hide historically polluted rows without deleting operator data.
            if item.get("status") == "open" and is_debris_unknown(
                str(item.get("text") or "")
            ):
                continue
            kind = item.get("kind") or "gap"
            item["title"] = item.get("text")
            item["label"] = (
                "framework-cannot-answer"
                if kind == "abstain"
                else "need-from-you"
                if kind == "gap"
                else kind
            )
            out.append(item)
        return out

    def resolve_unknown(
        self,
        session_id: str,
        uid: str,
        *,
        action: str,
        note: str | None = None,
    ) -> dict[str, Any]:
        if action not in ("user_provided", "dismiss"):
            raise ValueError("invalid_unknown_action")
        note_text = (note or "").strip()
        if action == "user_provided" and not note_text:
            raise ValueError("user_provided_note_required")
        if action == "dismiss" and not note_text:
            raise ValueError("dismiss_note_required")
        status = "user_provided" if action == "user_provided" else "dismissed"
        cur = self.app_db.conn.execute(
            """
            UPDATE client_unknowns SET status=?, user_note=?
            WHERE id=? AND session_id=?
            """,
            (status, note_text, uid, session_id),
        )
        self.app_db.conn.commit()
        if cur.rowcount == 0:
            raise KeyError("unknown_not_found")
        return {"id": uid, "status": status, "note": note_text}

    def mark_orient_seen(self, session_id: str) -> None:
        """Record that the operator opened the orientation map during an active journey."""
        row = self.app_db.conn.execute(
            """
            SELECT * FROM client_journeys
            WHERE session_id=? AND status='active' ORDER BY updated_at DESC LIMIT 1
            """,
            (session_id,),
        ).fetchone()
        if row is None:
            return
        journey = dict(row)
        flags = self._journey_skip_flags(journey)
        if flags.get("orient_seen"):
            return
        flags["orient_seen"] = True
        self.app_db.conn.execute(
            "UPDATE client_journeys SET skip_flags_json=?, updated_at=? WHERE id=?",
            (json.dumps(flags), _utc_now(), journey["id"]),
        )
        self.app_db.conn.commit()

    def orientation_map(self, session_id: str) -> dict[str, Any]:
        scope = self._load_scope_json(session_id) or {}
        highlighted_dims: set[int] = set()
        highlighted_phases: set[int] = set()
        for area in scope.get("areas") or []:
            aid = str(area.get("id", ""))
            dm = re.match(r"dimension-(\d+)", aid)
            ph = re.match(r"phase-(\d+)", aid)
            if dm:
                highlighted_dims.add(int(dm.group(1)))
            if ph:
                highlighted_phases.add(int(ph.group(1)))
        dimensions = {
            str(i): {
                "highlighted": i in highlighted_dims,
                "reason": "scope" if i in highlighted_dims else None,
            }
            for i in range(1, 13)
        }
        phases = {
            str(i): {
                "highlighted": i in highlighted_phases,
                "reason": "scope" if i in highlighted_phases else None,
            }
            for i in range(1, 8)
        }
        cells: dict[str, str] = {}
        if highlighted_dims and highlighted_phases:
            cells = {
                f"{d}-{p}": "scope" for d in highlighted_dims for p in highlighted_phases
            }
        elif highlighted_dims:
            cells = {
                f"{d}-{p}": "scope-dim"
                for d in highlighted_dims
                for p in range(1, 8)
            }
        elif highlighted_phases:
            cells = {
                f"{d}-{p}": "scope-phase"
                for p in highlighted_phases
                for d in range(1, 13)
            }
        # Viewing the map counts as orient progress for an active journey.
        self.mark_orient_seen(session_id)
        return {
            "dimensions": dimensions,
            "phases": phases,
            "cells": cells,
            "highlights": cells,
            "invented_scores_forbidden": True,
            "orient_seen": True,
        }

    def bind_repo_path(self, session_id: str, repo_path: str) -> dict[str, Any]:
        row = self._session_row(session_id)
        if row is None:
            raise KeyError("session_not_found")
        path = (repo_path or "").strip()
        if detect_remote_repo_url(path, None):
            return {
                "outcome": "refused",
                "code": "remote_repo_url_without_path",
                "message": "Remote repository URLs require a local checkout path.",
            }
        if path and not path.startswith("/") and not re.match(r"^[A-Za-z]:\\", path):
            if path.startswith("http://") or path.startswith("https://"):
                return {
                    "outcome": "refused",
                    "code": "remote_repo_url_without_path",
                    "message": "Bind an absolute local path, not a remote URL.",
                }
        now = _utc_now()
        self.app_db.conn.execute(
            "UPDATE client_sessions SET repo_path=?, updated_at=? WHERE id=?",
            (path or None, now, session_id),
        )
        self.app_db.conn.commit()
        return {"outcome": "accepted", "repo_path": path or None}

    def agent_packet(self, session_id: str) -> dict[str, Any]:
        msgs = self.list_messages(session_id)
        for m in reversed(msgs):
            if m.get("role") == "assistant" and m.get("structured"):
                st = m["structured"]
                return {
                    "kind": "grounded_answer",
                    "message_id": m["id"],
                    "coverage_or_refuse": st.get("status"),
                    "framework_refs": st.get("sources") or [],
                    "paths": {},
                    "payload": st,
                }
        link = self.app_db.conn.execute(
            """
            SELECT deliverable_id, markdown_path, type FROM client_artefact_links
            WHERE session_id=? ORDER BY created_at DESC LIMIT 1
            """,
            (session_id,),
        ).fetchone()
        if link:
            return {
                "kind": "deliverable",
                "deliverable_id": link["deliverable_id"],
                "paths": {"markdown": link["markdown_path"]},
                "type": link["type"],
            }
        return {"kind": "empty", "message": "No artefact or grounded turn yet."}

    def capability_spine(self) -> list[dict[str, Any]]:
        if self.capabilities is None:
            return []
        items: list[dict[str, Any]] = []
        for cap in self.capabilities.all():
            items.append(
                {
                    "capability_id": cap.id,
                    "enabled": cap.enabled,
                    "refuse_reason": cap.refuse_reason if not cap.enabled else None,
                    "follow_on_label": cap.title,
                }
            )
        return items

    def link_artefact(
        self,
        session_id: str,
        *,
        deliverable_id: str,
        type: str,
        markdown_path: str | None,
    ) -> None:
        self.app_db.conn.execute(
            """
            INSERT OR REPLACE INTO client_artefact_links(
              session_id, deliverable_id, type, markdown_path, created_at
            ) VALUES (?,?,?,?,?)
            """,
            (session_id, deliverable_id, type, markdown_path, _utc_now()),
        )
        self.app_db.conn.commit()

    # --- Working contexts ---
    def list_working_contexts(self) -> list[dict[str, Any]]:
        rows = self.app_db.conn.execute(
            "SELECT * FROM working_contexts ORDER BY updated_at DESC"
        ).fetchall()
        return [dict(r) for r in rows]

    def get_working_context(self, ctx_id: str) -> dict[str, Any] | None:
        row = self.app_db.conn.execute(
            "SELECT * FROM working_contexts WHERE id=?", (ctx_id,)
        ).fetchone()
        return dict(row) if row else None

    def create_working_context(self, body: dict[str, Any]) -> dict[str, Any]:
        cid = str(uuid.uuid4())
        now = _utc_now()
        name = str(body.get("name") or "Context").strip()
        self.app_db.conn.execute(
            """
            INSERT INTO working_contexts(
              id, name, org_product_label, notes, default_repo_path,
              default_presentation_level, default_scope_hints_json,
              created_at, updated_at
            ) VALUES (?,?,?,?,?,?,?,?,?)
            """,
            (
                cid,
                name,
                body.get("org_product_label"),
                body.get("notes"),
                body.get("default_repo_path"),
                body.get("default_presentation_level"),
                json.dumps(body.get("default_scope_hints"))
                if body.get("default_scope_hints")
                else None,
                now,
                now,
            ),
        )
        self.app_db.conn.commit()
        return self.get_working_context(cid) or {"id": cid, "name": name}

    def update_working_context(
        self, ctx_id: str, body: dict[str, Any]
    ) -> dict[str, Any] | None:
        existing = self.get_working_context(ctx_id)
        if existing is None:
            return None
        now = _utc_now()
        self.app_db.conn.execute(
            """
            UPDATE working_contexts SET
              name=?, org_product_label=?, notes=?, default_repo_path=?,
              default_presentation_level=?, default_scope_hints_json=?, updated_at=?
            WHERE id=?
            """,
            (
                body.get("name", existing["name"]),
                body.get("org_product_label", existing.get("org_product_label")),
                body.get("notes", existing.get("notes")),
                body.get("default_repo_path", existing.get("default_repo_path")),
                body.get(
                    "default_presentation_level",
                    existing.get("default_presentation_level"),
                ),
                json.dumps(body.get("default_scope_hints"))
                if body.get("default_scope_hints")
                else existing.get("default_scope_hints_json"),
                now,
                ctx_id,
            ),
        )
        self.app_db.conn.commit()
        return self.get_working_context(ctx_id)

    def delete_working_context(self, ctx_id: str) -> bool:
        cur = self.app_db.conn.execute(
            "DELETE FROM working_contexts WHERE id=?", (ctx_id,)
        )
        self.app_db.conn.commit()
        return cur.rowcount > 0

    # --- Journeys ---
    def journeys_catalogue(self) -> list[dict[str, Any]]:
        return enrich_catalogue()

    def _journey_skip_flags(self, journey: dict[str, Any]) -> dict[str, Any]:
        raw = journey.get("skip_flags_json")
        if not raw:
            return {}
        try:
            data = json.loads(raw)
            return data if isinstance(data, dict) else {}
        except json.JSONDecodeError:
            return {}

    def _journey_response(
        self,
        journey: dict[str, Any],
        *,
        step: str | None = None,
        status: str | None = None,
        blocked: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        phase = journey.get("phase")
        if phase is None:
            phase = phase_from_journey_key(str(journey.get("journey_key") or ""))
        else:
            phase = int(phase)
        step_id = step or str(journey.get("step") or JOURNEY_STEPS[0])
        payload = step_payload(step_id, phase)
        out: dict[str, Any] = {
            "journey_id": journey["id"],
            "session_id": journey.get("session_id"),
            "journey_key": journey.get("journey_key"),
            "phase": phase,
            "status": status or journey.get("status") or "active",
            **payload,
        }
        if blocked:
            out["blocked"] = blocked
        return out

    def start_journey(
        self, *, journey_key: str, session_id: str | None = None
    ) -> dict[str, Any]:
        if session_id is None:
            sess = self.create_session(title=f"Journey: {journey_key}")
            session_id = sess["id"]
        jid = str(uuid.uuid4())
        now = _utc_now()
        phase = phase_from_journey_key(journey_key)
        first = JOURNEY_STEPS[0]
        self.app_db.conn.execute(
            """
            INSERT INTO client_journeys(
              id, session_id, journey_key, step, status, updated_at, phase, skip_flags_json
            ) VALUES (?,?,?,?,?,?,?,?)
            """,
            (jid, session_id, journey_key, first, "active", now, phase, None),
        )
        self.app_db.conn.commit()
        journey = {
            "id": jid,
            "session_id": session_id,
            "journey_key": journey_key,
            "step": first,
            "status": "active",
            "phase": phase,
        }
        return self._journey_response(journey)

    def _session_has_artefact(self, session_id: str) -> bool:
        row = self.app_db.conn.execute(
            """
            SELECT 1 FROM client_artefact_links WHERE session_id=? LIMIT 1
            """,
            (session_id,),
        ).fetchone()
        return row is not None

    def _session_has_generate_refuse(self, session_id: str) -> bool:
        """True when latest assistant turn is abstain/refuse (generate honesty path)."""
        row = self.app_db.conn.execute(
            """
            SELECT coverage_status, structured_json FROM client_messages
            WHERE session_id=? AND role='assistant'
            ORDER BY created_at DESC, rowid DESC LIMIT 1
            """,
            (session_id,),
        ).fetchone()
        if row is None:
            return False
        if str(row["coverage_status"] or "") == "abstain":
            return True
        raw = row["structured_json"]
        if not raw:
            return False
        try:
            data = json.loads(raw)
        except json.JSONDecodeError:
            return False
        if not isinstance(data, dict):
            return False
        return bool(data.get("refuse") or data.get("code") in ("abstain", "refuse", "capability_disabled"))

    def _assert_journey_exit_ok(
        self,
        session_id: str,
        current_step: str,
        skip_flags: dict[str, Any],
    ) -> None:
        """Enforce exit criteria before leaving the current step."""
        if current_step in skip_flags:
            return
        sess = self._session_row(session_id) or {}
        if current_step == "situation":
            if not str(sess.get("situation") or "").strip():
                raise JourneyAdvanceBlockedError(
                    "situation_required",
                    "Enter a situation (Send) or skip=situation before advancing",
                    step="situation",
                )
        elif current_step == "scope":
            scope_state = str(sess.get("scope_state") or "none")
            if scope_state not in CONFIRMED_SCOPE_STATES:
                raise ScopeUnconfirmedError(
                    "Confirm scope (Accept / Narrow / Broaden) or skip=scope before advancing"
                )
        elif current_step == "evidence":
            # Optional bind: Advance only when repo_path bound or skip=evidence.
            if not str(sess.get("repo_path") or "").strip():
                raise JourneyAdvanceBlockedError(
                    "evidence_required",
                    "Bind a local repo path or skip=evidence before advancing",
                    step="evidence",
                )
        elif current_step == "orient":
            # Require map view (orient_seen) or labelled skip=orient.
            if not skip_flags.get("orient_seen"):
                raise JourneyAdvanceBlockedError(
                    "orient_required",
                    "Open the orientation map (or skip=orient) before advancing",
                    step="orient",
                )
        elif current_step == "generate":
            has_artefact = self._session_has_artefact(session_id)
            has_refuse = self._session_has_generate_refuse(session_id)
            if not has_artefact and not has_refuse:
                raise JourneyAdvanceBlockedError(
                    "generate_required",
                    "Generate a deliverable (or record an honest refuse) or skip=generate before review",
                    step="generate",
                )
        elif current_step == "review":
            # Leaving review completes the journey (handled by caller).
            return

    def advance_journey(
        self,
        session_id: str,
        *,
        exit: bool = False,
        skip: str | None = None,
    ) -> dict[str, Any]:
        row = self.app_db.conn.execute(
            """
            SELECT * FROM client_journeys
            WHERE session_id=? AND status='active' ORDER BY updated_at DESC LIMIT 1
            """,
            (session_id,),
        ).fetchone()
        if row is None:
            raise KeyError("journey_not_found")
        journey = dict(row)
        now = _utc_now()
        if exit:
            self.app_db.conn.execute(
                "UPDATE client_journeys SET status=?, updated_at=? WHERE id=?",
                ("exited", now, journey["id"]),
            )
            self.app_db.conn.commit()
            out = self._journey_response(journey, status="exited")
            out["status"] = "exited"
            return out

        skip_flags = self._journey_skip_flags(journey)
        skip_key = (skip or "").strip().lower() or None
        if skip_key:
            skip_flags[skip_key] = "user_skipped"
            self.app_db.conn.execute(
                "UPDATE client_journeys SET skip_flags_json=?, updated_at=? WHERE id=?",
                (json.dumps(skip_flags), now, journey["id"]),
            )
            self.app_db.conn.commit()
            journey["skip_flags_json"] = json.dumps(skip_flags)

        current_step = str(journey.get("step") or JOURNEY_STEPS[0])
        self._assert_journey_exit_ok(session_id, current_step, skip_flags)

        # Completing from review → completed (stay on review step)
        if current_step == "review":
            self.app_db.conn.execute(
                """
                UPDATE client_journeys
                SET status=?, updated_at=?, skip_flags_json=?
                WHERE id=?
                """,
                (
                    "completed",
                    now,
                    json.dumps(skip_flags) if skip_flags else journey.get("skip_flags_json"),
                    journey["id"],
                ),
            )
            self.app_db.conn.commit()
            journey["status"] = "completed"
            return self._journey_response(journey, step="review", status="completed")

        try:
            idx = JOURNEY_STEPS.index(current_step)
        except ValueError:
            idx = 0
        nxt = JOURNEY_STEPS[min(idx + 1, len(JOURNEY_STEPS) - 1)]
        # review is entered as active; completed only when advancing from review
        status = "active"
        skip_json = json.dumps(skip_flags) if skip_flags else journey.get("skip_flags_json")
        self.app_db.conn.execute(
            """
            UPDATE client_journeys
            SET step=?, status=?, updated_at=?, skip_flags_json=?
            WHERE id=?
            """,
            (nxt, status, now, skip_json, journey["id"]),
        )
        self.app_db.conn.commit()
        journey["step"] = nxt
        journey["status"] = status
        out = self._journey_response(journey, step=nxt, status=status)
        if current_step == "generate" and self._session_has_generate_refuse(session_id):
            out["refuse_visible"] = True
            out["entry_hint"] = (
                "Generate refused honestly — review the refuse message, then Advance to complete."
            )
        return out

    def invoke_skill_microflow(
        self,
        session_id: str,
        skill: Any,
    ) -> dict[str, Any]:
        """Run ≥1 grounded Client step from a curated skill (011 US3)."""
        if self.get_session(session_id) is None:
            raise KeyError("session_not_found")
        if skill is None:
            return {
                "outcome": "refused",
                "skill_id": None,
                "steps_done": [],
                "refuse": {
                    "code": "unknown_skill",
                    "message": "Skill not found in curated catalogue",
                },
                "next_hint": None,
            }

        skill_id = getattr(skill, "id", None) or ""
        refs = list(getattr(skill, "framework_refs", None) or [])
        situations = list(getattr(skill, "situations", None) or [])
        purpose = str(getattr(skill, "purpose", "") or "")
        playbook_steps = list(getattr(skill, "steps", None) or [])
        required_tools = list(getattr(skill, "required_tools", None) or [])
        optional_tools = list(getattr(skill, "optional_tools", None) or [])
        forbidden_tools = list(getattr(skill, "forbidden_tools", None) or [])
        success_outcome = getattr(skill, "success_outcome", None)
        success_trajectory = getattr(skill, "success_trajectory", None)
        if not refs:
            return {
                "outcome": "refused",
                "skill_id": skill_id,
                "steps_done": [],
                "refuse": {
                    "code": "ungrounded_skill",
                    "message": "Skill has no framework_refs; refuse micro-flow",
                },
                "next_hint": None,
            }

        # 012 handoff — required tools must be live; empty required ⇒ offline-valid
        missing_required = [t for t in required_tools if t not in ALLOWED_TOOL_IDS]
        if missing_required:
            return {
                "outcome": "refused",
                "skill_id": skill_id,
                "steps_done": [],
                "refuse": {
                    "code": "required_tool_unavailable",
                    "message": (
                        "Required tool(s) unavailable: "
                        + ", ".join(missing_required)
                    ),
                    "tools": missing_required,
                },
                "next_hint": None,
                "required_tools": required_tools,
                "forbidden_tools": forbidden_tools,
            }

        steps_done: list[dict[str, Any]] = []
        row = self._session_row(session_id) or {}
        situation_now = (row.get("situation") or "").strip()

        # 1) Situation hint from curated skill copy
        hint_bits = [purpose] + situations[:2]
        hint = " ".join(b for b in hint_bits if b).strip()
        if hint and not situation_now:
            title = hint[:72] + ("…" if len(hint) > 72 else "")
            now = _utc_now()
            self.app_db.conn.execute(
                """
                UPDATE client_sessions
                SET situation=?, title=?, updated_at=?
                WHERE id=?
                """,
                (hint, title, now, session_id),
            )
            steps_done.append(
                {
                    "id": "situation_set",
                    "label": "Situation seeded from skill",
                    "effect": "situation_set",
                }
            )
            situation_now = hint
        elif hint:
            steps_done.append(
                {
                    "id": "situation_hint",
                    "label": "Situation hint available from skill",
                    "effect": "situation_hint",
                    "text": hint[:240],
                }
            )

        # 2) Soft-propose scope from refs / situation (never silent accept)
        ref_blob = " ".join(
            str(r.get("path") or r.get("manifest_id") or "") for r in refs if isinstance(r, dict)
        )
        propose_note = f"{situation_now} {ref_blob}".strip() or purpose
        scope_result = self.apply_scope(session_id, "propose", propose_note)
        steps_done.append(
            {
                "id": "scope_proposed",
                "label": "Scope proposed from skill refs (soft-confirm)",
                "effect": "scope_proposed",
                "scope_state": scope_result.get("scope_state"),
            }
        )

        # 3) Passage open request — Client MUST call openPassage; effect is honest
        first_ref = next((r for r in refs if isinstance(r, dict)), {})
        passage = str(first_ref.get("path") or first_ref.get("manifest_id") or "")
        open_passage: str | None = None
        if passage:
            open_passage = passage
            steps_done.append(
                {
                    "id": "passage_open_requested",
                    "label": "Open framework passage",
                    "effect": "passage_open_requested",
                    "path": passage,
                }
            )

        self.app_db.conn.commit()
        next_hint = (
            "Accept or adjust proposed scope, then Generate or continue the journey."
            if scope_result.get("scope_state") == "proposed"
            else "Continue with Generate or Orient using the skill’s framework refs."
        )
        return {
            "outcome": "step_completed",
            "skill_id": skill_id,
            "session_id": session_id,
            "title": getattr(skill, "title", skill_id),
            "purpose": purpose,
            "steps": playbook_steps,
            "steps_done": steps_done,
            "next_hint": next_hint,
            "open_passage": open_passage,
            "scope_state": scope_result.get("scope_state"),
            "scope_proposal": scope_result.get("scope_proposal"),
            "required_tools": required_tools,
            "optional_tools": optional_tools,
            "forbidden_tools": forbidden_tools,
            "success_outcome": success_outcome,
            "success_trajectory": success_trajectory,
            "refuse": None,
        }

    def setup_checklist(self) -> dict[str, Any]:
        checks: list[dict[str, Any]] = []
        if self.health is None:
            checks.append({"id": "health", "ok": False, "message": "Health not wired"})
        else:
            report = self.health.report()
            checks.append(
                {
                    "id": "framework",
                    "ok": report.framework_reachable,
                    "message": "Framework path reachable",
                }
            )
            checks.append(
                {
                    "id": "index",
                    "ok": report.index_ok,
                    "message": "Search index",
                }
            )
        degraded = not all(c.get("ok", False) for c in checks)
        return {"checks": checks, "degraded_ok": degraded, "acknowledged": False}

    def cursor_handoff_packet(self, session_id: str) -> dict[str, Any]:
        packet = self.agent_packet(session_id)
        packet["session_id"] = session_id
        packet["handoff"] = "continue_in_cursor"
        return packet
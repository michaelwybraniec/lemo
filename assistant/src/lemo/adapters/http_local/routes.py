"""Contract HTTP routes for Lemo Client (010)."""

from __future__ import annotations

import html
import json
import uuid
import zipfile
from pathlib import Path
from typing import Any, Callable

from lemo.adapters.http_local.deps import HttpDeps
from lemo.adapters.http_local.json_util import err, ok, read_json
from lemo.adapters.outputs_fs.store import OutputsFsStore
from lemo.application.diagnostics.service import assert_framework_readonly
from lemo.application.retrieval.paths import ASSISTANT_ROOT

try:
    from starlette.requests import Request
    from starlette.responses import JSONResponse, Response, StreamingResponse
    from starlette.routing import Route
except ImportError:  # pragma: no cover
    Route = Any  # type: ignore[misc, assignment]
    Request = Any  # type: ignore[misc, assignment]

WORKING_DIR = ASSISTANT_ROOT / "outputs" / "working"
BACKUP_DIR = ASSISTANT_ROOT / "data" / "backups"
ATTACHMENTS_DIR = ASSISTANT_ROOT / "data" / "attachments"

ALLOWED_ATTACHMENT_SUFFIX = frozenset(
    {".md", ".txt", ".json", ".log", ".csv", ".yaml", ".yml"}
)

_PACKET_SNAPSHOT_KEYS = frozenset(
    {
        "session_id",
        "situation",
        "messages",
        "scope_json",
        "scope_state",
        "title",
        "presentation_level",
        "repo_path",
        "working_context_id",
    }
)
_PACKET_REQUIRED_ANY = _PACKET_SNAPSHOT_KEYS | {
    "handoff",
    "claims",
    "deliverable_id",
    "refs",
}


def _load_output_json(store: OutputsFsStore, output_id: str) -> dict[str, Any] | None:
    for entry in store.load_index():
        if entry.id != output_id or not entry.path_json:
            continue
        path = ASSISTANT_ROOT / entry.path_json
        if path.is_file():
            return json.loads(path.read_text(encoding="utf-8"))
    return None


def _gap_summary(data: dict[str, Any]) -> dict[str, Any]:
    body = data.get("body") if isinstance(data.get("body"), dict) else {}
    covered = body.get("covered") or []
    gaps = body.get("gaps") or []
    title = str(data.get("title") or body.get("situation") or "")[:200]
    return {
        "title": title,
        "covered_count": len(covered),
        "gaps_count": len(gaps),
    }


def build_routes(deps: HttpDeps) -> list[Route]:
    lemo = deps.lemo
    conv = deps.conversation
    llm = deps.llm

    async def health(_: Request) -> JSONResponse:
        report = lemo.health.report()
        payload: dict[str, Any] = report.to_dict()
        payload["http_adapter"] = "http_local"
        payload["bind"] = "127.0.0.1"
        payload["connectivity"] = "ok" if report.framework_reachable else "degraded"
        return JSONResponse(payload)

    async def disclosure(_: Request) -> JSONResponse:
        return JSONResponse(
            {
                "cloud_disclosure": (
                    "When a cloud model is configured, prompts and retrieved "
                    "passages may be sent to that provider. Framework files and "
                    "outputs can remain local. Cursor allowance is spent only "
                    "in Cursor via MCP handoff — not via Client auto-login."
                ),
                "llm_configured": llm.llm_configured(),
                "lane": llm.get_lane(),
            }
        )

    async def diagnostics(_: Request) -> JSONResponse:
        return JSONResponse(lemo.diagnostics.report())

    # --- Sessions ---
    async def create_session(request: Request) -> JSONResponse:
        data = await read_json(request)
        session = conv.create_session(
            title=data.get("title") if isinstance(data.get("title"), str) else None,
            situation=data.get("situation") if isinstance(data.get("situation"), str) else None,
            working_context_id=data.get("working_context_id")
            if isinstance(data.get("working_context_id"), str)
            else None,
        )
        return ok(session, status=201)

    async def list_sessions(_: Request) -> JSONResponse:
        return ok({"sessions": conv.list_sessions()})

    async def get_session(request: Request) -> JSONResponse:
        sid = request.path_params["session_id"]
        session = conv.get_session(sid)
        if session is None:
            return err("session_not_found", "Session not found", status=404)
        return ok({"session": session, "messages": conv.list_messages(sid)})

    def _wants_message_stream(request: Request) -> bool:
        if request.query_params.get("stream") in ("1", "true", "yes"):
            return True
        accept = (request.headers.get("accept") or "").lower()
        return "text/event-stream" in accept

    async def post_message(request: Request) -> JSONResponse | StreamingResponse:
        sid = request.path_params["session_id"]
        data = await read_json(request)
        text = data.get("text")
        if not isinstance(text, str):
            return err("invalid_message", "text required")
        level = data.get("presentation_level")
        pres = level if isinstance(level, str) else None

        if _wants_message_stream(request):

            async def fused_turn_stream():
                yield f"event: status\ndata: {json.dumps({'phase': 'retrieving'})}\n\n"
                yield f"event: status\ndata: {json.dumps({'phase': 'grounding'})}\n\n"
                try:
                    turn = conv.add_turn(sid, text, presentation_level=pres)
                except KeyError:
                    err_body = {
                        "code": "session_not_found",
                        "message": "Session not found",
                    }
                    yield f"event: error\ndata: {json.dumps(err_body)}\n\n"
                    return
                except ValueError as exc:
                    err_body = {"code": "invalid_message", "message": str(exc)}
                    yield f"event: error\ndata: {json.dumps(err_body)}\n\n"
                    return
                yield f"event: final\ndata: {json.dumps(turn)}\n\n"

            return StreamingResponse(
                fused_turn_stream(),
                media_type="text/event-stream",
            )

        try:
            turn = conv.add_turn(sid, text, presentation_level=pres)
        except KeyError:
            return err("session_not_found", "Session not found", status=404)
        except ValueError as exc:
            return err("invalid_message", str(exc))
        return ok(turn)

    async def post_scope(request: Request) -> JSONResponse:
        sid = request.path_params["session_id"]
        data = await read_json(request)
        action = data.get("action")
        if not isinstance(action, str):
            return err("invalid_scope_action", "action required")
        try:
            result = conv.apply_scope(sid, action, data.get("note"))
        except KeyError:
            return err("session_not_found", "Session not found", status=404)
        except ValueError as exc:
            return err("invalid_scope_action", str(exc))
        return ok(result)

    async def post_presentation(request: Request) -> JSONResponse:
        sid = request.path_params["session_id"]
        data = await read_json(request)
        level = data.get("presentation_level")
        try:
            result = conv.set_presentation_level(
                sid, level if isinstance(level, str) else None
            )
        except KeyError:
            return err("session_not_found", "Session not found", status=404)
        except ValueError as exc:
            return err("invalid_presentation_level", str(exc))
        return ok(result)

    async def get_memory(request: Request) -> JSONResponse:
        sid = request.path_params["session_id"]
        try:
            return ok(conv.memory_snapshot(sid))
        except KeyError:
            return err("session_not_found", "Session not found", status=404)

    async def get_split(request: Request) -> JSONResponse:
        sid = request.path_params["session_id"]
        if conv.get_session(sid) is None:
            return err("session_not_found", "Session not found", status=404)
        return ok(conv.split_view(sid))

    async def get_unknowns(request: Request) -> JSONResponse:
        sid = request.path_params["session_id"]
        if conv.get_session(sid) is None:
            return err("session_not_found", "Session not found", status=404)
        return ok({"unknowns": conv.list_unknowns(sid)})

    async def post_unknown(request: Request) -> JSONResponse:
        sid = request.path_params["session_id"]
        uid = request.path_params["uid"]
        data = await read_json(request)
        action = data.get("action", "user_provided")
        try:
            result = conv.resolve_unknown(
                sid, uid, action=str(action), note=data.get("note")
            )
        except KeyError:
            return err("unknown_not_found", "Unknown item not found", status=404)
        except ValueError as exc:
            return err("invalid_unknown_action", str(exc))
        return ok(result)

    async def get_map(request: Request) -> JSONResponse:
        sid = request.path_params["session_id"]
        if conv.get_session(sid) is None:
            return err("session_not_found", "Session not found", status=404)
        return ok(conv.orientation_map(sid))

    async def post_repo_path(request: Request) -> JSONResponse:
        sid = request.path_params["session_id"]
        data = await read_json(request)
        path = data.get("repo_path", "")
        if not isinstance(path, str):
            return err("invalid_repo_path", "repo_path must be string")
        if conv.get_session(sid) is None:
            return err("session_not_found", "Session not found", status=404)
        return ok(conv.bind_repo_path(sid, path))

    async def get_agent_packet(request: Request) -> JSONResponse:
        sid = request.path_params["session_id"]
        if conv.get_session(sid) is None:
            return err("session_not_found", "Session not found", status=404)
        return ok(conv.agent_packet(sid))

    async def get_spine(request: Request) -> JSONResponse:
        sid = request.path_params["session_id"]
        if conv.get_session(sid) is None:
            return err("session_not_found", "Session not found", status=404)
        return ok({"items": conv.capability_spine(), "session_id": sid})

    async def cursor_handoff(request: Request) -> JSONResponse:
        sid = request.path_params["session_id"]
        if conv.get_session(sid) is None:
            return err("session_not_found", "Session not found", status=404)
        return ok(conv.cursor_handoff_packet(sid))

    async def session_events(request: Request) -> StreamingResponse | JSONResponse:
        sid = request.path_params["session_id"]
        if conv.get_session(sid) is None:
            return err("session_not_found", "Session not found", status=404)

        async def event_stream():
            flow = request.query_params.get("flow", "turn")
            yield f"event: status\ndata: {json.dumps({'phase': 'retrieving', 'flow': flow})}\n\n"
            yield f"event: status\ndata: {json.dumps({'phase': 'grounding', 'flow': flow})}\n\n"
            if flow == "generate":
                yield f"event: status\ndata: {json.dumps({'phase': 'synthesizing', 'flow': flow})}\n\n"
                yield f"event: status\ndata: {json.dumps({'phase': 'validating', 'flow': flow})}\n\n"
            if request.query_params.get("simulate_turn") == "1":
                from lemo.application.conversation.service import grounded_view

                session = conv.get_session(sid) or {}
                query = session.get("situation") or "Explain current scope"
                result = lemo.explain.explain(str(query))
                pres = session.get("presentation_level")
                grounded = grounded_view(result, presentation_level=pres)
                yield f"event: final\ndata: {json.dumps(grounded)}\n\n"
            else:
                note = {
                    "note": "idle",
                    "hint": "POST /messages remains the primary sync turn API",
                }
                yield f"event: heartbeat\ndata: {json.dumps(note)}\n\n"

        return StreamingResponse(event_stream(), media_type="text/event-stream")

    # --- Framework wrappers ---
    async def explain_post_fixed(request: Request) -> JSONResponse:
        data = await read_json(request)
        query = data.get("query") or data.get("text") or ""
        if not isinstance(query, str) or not query.strip():
            return err("invalid_query", "query required")
        if not lemo.health.framework_reachable():
            return ok(
                {
                    "status": "abstain",
                    "code": "framework_unreachable",
                    "abstain_reason": f"Framework path missing: {lemo.health.framework_path}",
                }
            )
        result = lemo.explain.explain(query.strip())
        from lemo.application.conversation.service import grounded_view

        return ok(grounded_view(result, presentation_level=None))

    async def search_post(request: Request) -> JSONResponse:
        data = await read_json(request)
        query = data.get("query") or ""
        top_k = int(data.get("top_k", 8))
        if not lemo.health.framework_reachable():
            return ok(
                {
                    "hits": [],
                    "degraded": True,
                    "code": "framework_unreachable",
                }
            )
        hits = lemo.retrieval.search(str(query), top_k=top_k)
        if not hits:
            return ok({"hits": [], "degraded": True, "code": "index_empty"})
        return ok({"hits": [h.to_dict() for h in hits], "degraded": False})

    async def catalogue_get(request: Request) -> JSONResponse:
        filt: dict[str, Any] = {}
        for key in ("type", "manifest_kind", "path_prefix"):
            val = request.query_params.get(key)
            if val:
                filt[key] = val
        concepts = lemo.catalogue.browse(filter=filt or None)
        return ok({"concepts": [c.to_dict() for c in concepts], "count": len(concepts)})

    async def catalogue_related(request: Request) -> JSONResponse:
        cid = request.path_params["concept_id"]
        concept = lemo.catalogue.get(cid)
        if concept is None:
            return err("not_found", "Concept not found", status=404)
        rels = lemo.catalogue.related(cid)
        return ok(
            {
                "concept_id": cid,
                "relationships": [r.to_dict() for r in rels],
                "inferred_labelled": True,
            }
        )

    async def skills_discover(request: Request) -> JSONResponse:
        data = await read_json(request)
        situation = (
            data.get("situation") or data.get("text") or data.get("query") or ""
        )
        skills = lemo.skills.discover(str(situation), top_k=int(data.get("top_k", 5)))
        return ok(
            {
                "skills": [s.to_dict() for s in skills],
                "count": len(skills),
                "curated_only": True,
            }
        )

    async def capabilities_get(_: Request) -> JSONResponse:
        caps = lemo.capabilities.all()
        return ok(
            {
                "capabilities": [c.to_dict() for c in caps],
                "count": len(caps),
            }
        )

    async def deliverable_generate(request: Request) -> JSONResponse:
        data = await read_json(request)
        dtype = data.get("type", "gap_analysis")
        situation = data.get("situation", "")
        options = data.get("options") if isinstance(data.get("options"), dict) else {}
        sid = data.get("session_id")
        if sid:
            session = conv.get_session(str(sid))
            if session:
                if not situation:
                    situation = session.get("situation") or session.get("title") or ""
                if not options.get("repo_path") and session.get("repo_path"):
                    options = {**options, "repo_path": session["repo_path"]}
        result = lemo.deliverables.generate(
            type=str(dtype), situation=str(situation), options=options
        )
        if result.get("deliverable_id") and sid:
            conv.link_artefact(
                str(sid),
                deliverable_id=str(result["deliverable_id"]),
                type=str(dtype),
                markdown_path=result.get("path_md"),
            )
        # Normalize for Client UI
        if result.get("deliverable_id") and "artefact" not in result:
            result["artefact"] = {
                "id": result["deliverable_id"],
                "type": dtype,
                "title": result.get("title") or dtype,
            }
        return ok(result)

    async def deliverable_validate(request: Request) -> JSONResponse:
        data = await read_json(request)
        result = lemo.deliverables.validate(
            path=data.get("path"),
            json_obj=data.get("json"),
        )
        return ok(result.to_dict())

    async def outputs_list(_: Request) -> JSONResponse:
        store = lemo.deliverables.outputs
        entries = [e.to_dict() for e in store.load_index()]
        return ok({"entries": entries, "count": len(entries)})

    async def outputs_get(request: Request) -> JSONResponse:
        oid = request.path_params["output_id"]
        store: OutputsFsStore = lemo.deliverables.outputs
        for e in store.load_index():
            if e.id == oid:
                md = None
                js = None
                root = store.root
                if e.path_md:
                    p = root / Path(e.path_md).name if "/" not in e.path_md else ASSISTANT_ROOT / e.path_md
                    if not p.is_file():
                        p = ASSISTANT_ROOT / e.path_md
                    if p.is_file():
                        md = p.read_text(encoding="utf-8")
                if e.path_json:
                    p = ASSISTANT_ROOT / e.path_json
                    if p.is_file():
                        js = json.loads(p.read_text(encoding="utf-8"))
                return ok({"entry": e.to_dict(), "markdown": md, "json": js})
        return err("not_found", "Output not found", status=404)

    # --- Contexts ---
    async def contexts_list(_: Request) -> JSONResponse:
        return ok({"contexts": conv.list_working_contexts()})

    async def contexts_create(request: Request) -> JSONResponse:
        data = await read_json(request)
        ctx = conv.create_working_context(data)
        return ok(ctx, status=201)

    async def contexts_get(request: Request) -> JSONResponse:
        cid = request.path_params["context_id"]
        ctx = conv.get_working_context(cid)
        if ctx is None:
            return err("not_found", "Context not found", status=404)
        return ok(ctx)

    async def contexts_patch(request: Request) -> JSONResponse:
        cid = request.path_params["context_id"]
        data = await read_json(request)
        ctx = conv.update_working_context(cid, data)
        if ctx is None:
            return err("not_found", "Context not found", status=404)
        return ok(ctx)

    async def contexts_delete(request: Request) -> JSONResponse:
        cid = request.path_params["context_id"]
        if not conv.delete_working_context(cid):
            return err("not_found", "Context not found", status=404)
        return ok({"deleted": cid})

    # --- Journeys ---
    async def journeys_list(_: Request) -> JSONResponse:
        return ok({"journeys": conv.journeys_catalogue()})

    async def journey_start_phase1(request: Request) -> JSONResponse:
        data = await read_json(request)
        return ok(
            conv.start_journey(
                journey_key="phase-01-understand-current-state",
                session_id=data.get("session_id"),
            ),
            status=201,
        )

    async def journey_start(request: Request) -> JSONResponse:
        phase = request.path_params["phase"]
        from lemo.application.conversation.journey_steps import JOURNEY_CATALOGUE

        journey_key: str | None = None
        needle = phase.strip().lower()
        for item in JOURNEY_CATALOGUE:
            jid = item["id"]
            if jid == needle or jid.startswith(f"{needle}-"):
                journey_key = jid
                break
        if journey_key is None:
            return err("journey_not_found", f"Unknown journey: {phase}", status=404)
        data = await read_json(request)
        session_id = data.get("session_id") if isinstance(data, dict) else None
        return ok(
            conv.start_journey(journey_key=journey_key, session_id=session_id),
            status=201,
        )

    async def journey_advance(request: Request) -> JSONResponse:
        sid = request.path_params["session_id"]
        data = await read_json(request)
        skip = data.get("skip") if isinstance(data, dict) else None
        try:
            from lemo.application.conversation.service import JourneyAdvanceBlockedError

            return ok(
                conv.advance_journey(
                    sid,
                    exit=bool(data.get("exit")),
                    skip=str(skip) if skip else None,
                )
            )
        except JourneyAdvanceBlockedError as exc:
            return err(
                exc.code,
                str(exc),
                status=409,
                details={"blocked": {"code": exc.code, "step": exc.step}},
            )
        except KeyError:
            return err("journey_not_found", "No active journey", status=404)

    # --- LLM settings ---
    async def llm_presets(_: Request) -> JSONResponse:
        return ok({"presets": llm.presets()})

    async def llm_profiles_list(_: Request) -> JSONResponse:
        return ok({"profiles": llm.list_profiles()})

    async def llm_profile_create(request: Request) -> JSONResponse:
        data = await read_json(request)
        prof = llm.create_profile(
            name=str(data.get("name", "Profile")),
            provider=str(data.get("provider", "openai_compatible")),
            model=data.get("model"),
            base_url=data.get("base_url"),
            api_key=data.get("api_key"),
        )
        return ok(prof, status=201)

    async def llm_profile_update(request: Request) -> JSONResponse:
        pid = request.path_params["profile_id"]
        data = await read_json(request)
        prof = llm.update_profile(pid, data)
        if prof is None:
            return err("not_found", "Profile not found", status=404)
        return ok(prof)

    async def llm_profile_delete(request: Request) -> JSONResponse:
        pid = request.path_params["profile_id"]
        if not llm.delete_profile(pid):
            return err("not_found", "Profile not found", status=404)
        return ok({"deleted": pid})

    async def llm_lane(request: Request) -> JSONResponse:
        data = await read_json(request)
        lane = data.get("lane", "none")
        result = llm.set_lane(str(lane))
        if result.get("code"):
            return err(result["code"], result.get("message", "invalid"))
        return ok(result)

    async def llm_active(request: Request) -> JSONResponse:
        data = await read_json(request)
        pid = data.get("profile_id")
        return ok(llm.set_active_profile(pid if isinstance(pid, str) else None))

    async def llm_test(request: Request) -> JSONResponse:
        pid = request.path_params["profile_id"]
        return ok(llm.test_profile(pid))

    async def llm_template(request: Request) -> JSONResponse:
        preset = request.path_params["preset"]
        body = llm.template_body(preset)
        if body.get("code") == "not_found":
            return err("not_found", body["message"], status=404)
        return ok(body)

    async def llm_paste(request: Request) -> JSONResponse:
        data = await read_json(request)
        doc = data.get("document") or data.get("text") or ""
        result = llm.paste_config(str(doc))
        if result.get("code"):
            return err(result["code"], result["message"])
        return ok(result, status=201)

    async def llm_export(request: Request) -> JSONResponse:
        pid = request.path_params["profile_id"]
        include = request.query_params.get("include_secret") == "confirm"
        body = llm.export_profile(pid, include_secret=include)
        if body is None:
            return err("not_found", "Profile not found", status=404)
        return ok(body)

    async def llm_cursor_snippet(_: Request) -> JSONResponse:
        return ok(llm.cursor_snippet())

    # --- Professional depth ---
    async def setup_get(_: Request) -> JSONResponse:
        return ok(conv.setup_checklist())

    async def framework_passage(request: Request) -> JSONResponse:
        path = request.query_params.get("path") or ""
        if not path:
            return err("path_required", "path query required")
        fw = lemo.health.framework_path
        if not fw.is_dir():
            return err("framework_unreachable", "Framework not available", status=503)
        target = (fw / path).resolve()
        try:
            target.relative_to(fw.resolve())
        except ValueError:
            return err("path_forbidden", "Path outside framework")
        if not target.is_file():
            return err("not_found", "Passage not found", status=404)
        return ok({"path": path, "content": target.read_text(encoding="utf-8")[:50000]})

    async def glossary_term(request: Request) -> JSONResponse:
        term = request.path_params["term"]
        needle = term.lower().strip()
        if not needle:
            return err("term_required", "term required")
        # Prefer framework glossary / definition files when present
        fw = lemo.health.framework_path
        glossary_roots = [
            fw / "glossary",
            fw / "docs" / "glossary",
            fw / "reference" / "glossary",
        ]
        for root in glossary_roots:
            if not root.is_dir():
                continue
            for path in sorted(root.rglob("*")):
                if not path.is_file():
                    continue
                if needle.replace(" ", "-") in path.stem.lower() or needle in path.stem.lower():
                    text = path.read_text(encoding="utf-8")[:4000]
                    return ok(
                        {
                            "term": term,
                            "definition": text.strip(),
                            "path": str(path.relative_to(fw)),
                            "source": "framework_glossary",
                        }
                    )
        concepts = lemo.catalogue.browse()
        for c in concepts:
            label = (getattr(c, "label", None) or getattr(c, "title", None) or "")
            cid = (getattr(c, "id", None) or "")
            summary = (
                getattr(c, "summary", None)
                or getattr(c, "description", None)
                or getattr(c, "blurb", None)
                or ""
            )
            if needle in label.lower() or needle in cid.lower():
                definition = str(summary).strip() if summary else None
                if not definition:
                    return err(
                        "not_in_glossary",
                        "Catalogue match found but no sourced definition; refusing label-echo.",
                        status=404,
                    )
                return ok(
                    {
                        "term": term,
                        "definition": definition,
                        "concept_id": c.id,
                        "label": label,
                        "source": "catalogue_summary",
                    }
                )
        return err("not_in_glossary", "Term not in catalogue/glossary", status=404)

    async def templates_list(_: Request) -> JSONResponse:
        tpl_root = lemo.health.framework_path / "templates"
        items: list[dict[str, str]] = []
        if tpl_root.is_dir():
            for p in sorted(tpl_root.glob("*.md")):
                items.append({"id": p.stem, "title": p.stem, "path": str(p.relative_to(tpl_root))})
        return ok({"templates": items})

    async def template_start(request: Request) -> JSONResponse:
        tid = request.path_params["template_id"]
        tpl_root = lemo.health.framework_path / "templates"
        src = tpl_root / f"{tid}.md"
        if not src.is_file():
            return err("not_found", "Template not found", status=404)
        WORKING_DIR.mkdir(parents=True, exist_ok=True)
        dest = WORKING_DIR / f"{tid}-{uuid.uuid4().hex[:8]}.md"
        assert_framework_readonly(dest, lemo.health.framework_path)
        dest.write_text(src.read_text(encoding="utf-8"), encoding="utf-8")
        return ok({"working_path": str(dest.relative_to(ASSISTANT_ROOT))}, status=201)

    async def drafts_list(_: Request) -> JSONResponse:
        rows = lemo.app_db.conn.execute(
            "SELECT id, session_id, payload_json, updated_at FROM client_drafts ORDER BY updated_at DESC"
        ).fetchall()
        drafts: list[dict[str, Any]] = []
        for r in rows:
            item = dict(r)
            payload: dict[str, Any] = {}
            raw = item.pop("payload_json", None)
            if raw:
                try:
                    payload = json.loads(raw)
                except json.JSONDecodeError:
                    payload = {"text": raw}
            item["payload"] = payload
            item["text"] = payload.get("text") if isinstance(payload, dict) else None
            drafts.append(item)
        return ok({"drafts": drafts})

    async def drafts_upsert(request: Request) -> JSONResponse:
        data = await read_json(request)
        did = data.get("id") or str(uuid.uuid4())
        from datetime import datetime, timezone

        now = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
        payload = data.get("payload")
        if not isinstance(payload, dict):
            payload = {
                "text": data.get("text", ""),
                "session_id": data.get("session_id"),
            }
        elif "text" not in payload and data.get("text"):
            payload = {**payload, "text": data.get("text")}
        lemo.app_db.conn.execute(
            """
            INSERT INTO client_drafts(id, session_id, payload_json, updated_at)
            VALUES (?,?,?,?)
            ON CONFLICT(id) DO UPDATE SET payload_json=excluded.payload_json,
              session_id=excluded.session_id, updated_at=excluded.updated_at
            """,
            (did, data.get("session_id"), json.dumps(payload), now),
        )
        lemo.app_db.conn.commit()
        return ok({"id": did, "updated_at": now, "text": payload.get("text")})

    async def audit_egress(_: Request) -> JSONResponse:
        rows = lemo.app_db.conn.execute(
            "SELECT id, lane, action, scrubbed_detail, created_at FROM egress_audit ORDER BY created_at DESC LIMIT 200"
        ).fetchall()
        return ok({"entries": [dict(r) for r in rows]})

    async def feedback_post(request: Request) -> JSONResponse:
        data = await read_json(request)
        from datetime import datetime, timezone

        fid = str(uuid.uuid4())
        now = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
        lemo.app_db.conn.execute(
            """
            INSERT INTO client_feedback(id, session_id, message_id, rating, reason, created_at)
            VALUES (?,?,?,?,?,?)
            """,
            (
                fid,
                data.get("session_id"),
                data.get("message_id"),
                str(data.get("rating", "up")),
                data.get("reason"),
                now,
            ),
        )
        lemo.app_db.conn.commit()
        return ok({"id": fid}, status=201)

    async def feedback_export(_: Request) -> JSONResponse:
        rows = lemo.app_db.conn.execute("SELECT * FROM client_feedback").fetchall()
        return ok({"feedback": [dict(r) for r in rows]})

    async def packets_import(request: Request) -> JSONResponse:
        data = await read_json(request)
        if not isinstance(data, dict):
            return err("corrupt_packet", "Packet must be a JSON object")
        if not any(k in data for k in _PACKET_REQUIRED_ANY):
            return err(
                "corrupt_packet",
                "Packet must include session snapshot, handoff, claims, deliverable_id, or refs",
            )
        sid = data.get("session_id")
        created = False
        if not sid or conv.get_session(sid) is None:
            title = "Imported packet"
            if isinstance(data.get("situation"), str):
                title = data["situation"][:72]
            sess = conv.create_session(title=title, situation=data.get("situation"))
            sid = sess["id"]
            created = True
        restored: dict[str, Any] = {}
        scope_state = data.get("scope_state")
        scope_json = data.get("scope_json") or data.get("scope_proposal")
        if scope_state or scope_json:
            import json as _json
            from datetime import datetime, timezone

            now = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
            payload = scope_json if isinstance(scope_json, str) else _json.dumps(scope_json or {})
            state_val = str(scope_state or (scope_json.get("state") if isinstance(scope_json, dict) else "proposed"))
            lemo.app_db.conn.execute(
                """
                UPDATE client_sessions
                SET scope_state=?, scope_json=?, updated_at=?
                WHERE id=?
                """,
                (state_val, payload, now, sid),
            )
            lemo.app_db.conn.commit()
            restored["scope_state"] = state_val
        deliverable_id = data.get("deliverable_id") or (
            (data.get("paths") or {}).get("deliverable_id") if isinstance(data.get("paths"), dict) else None
        )
        if isinstance(data.get("refs"), dict):
            deliverable_id = deliverable_id or data["refs"].get("deliverable_id")
        if deliverable_id:
            from datetime import datetime, timezone

            now = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
            lemo.app_db.conn.execute(
                """
                INSERT OR REPLACE INTO client_artefact_links(session_id, deliverable_id, type, markdown_path, created_at)
                VALUES (?,?,?,?,?)
                """,
                (
                    sid,
                    str(deliverable_id),
                    data.get("type") or "gap_analysis",
                    (data.get("paths") or {}).get("markdown")
                    if isinstance(data.get("paths"), dict)
                    else None,
                    now,
                ),
            )
            lemo.app_db.conn.commit()
            restored["deliverable_id"] = str(deliverable_id)
        return ok(
            {
                "session_id": sid,
                "imported": True,
                "created": created,
                "restored": restored,
                "fields": list(data.keys()),
            }
        )

    async def backup_create(_: Request) -> JSONResponse:
        BACKUP_DIR.mkdir(parents=True, exist_ok=True)
        name = f"backup-{uuid.uuid4().hex[:12]}.zip"
        archive = BACKUP_DIR / name
        with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as zf:
            db = lemo.app_db.path
            if db.is_file():
                zf.write(db, arcname="lemo-app.sqlite")
            rows = lemo.app_db.conn.execute("SELECT * FROM client_feedback").fetchall()
            if rows:
                payload = {"feedback": [dict(r) for r in rows]}
                zf.writestr(
                    "feedback.json",
                    json.dumps(payload, indent=2, ensure_ascii=False) + "\n",
                )
            if ATTACHMENTS_DIR.is_dir():
                for path in sorted(ATTACHMENTS_DIR.iterdir()):
                    if path.is_file():
                        zf.write(path, arcname=f"attachments/{path.name}")
        return ok({"archive": str(archive.relative_to(ASSISTANT_ROOT))}, status=201)

    async def backup_restore(request: Request) -> JSONResponse:
        import base64

        data = await read_json(request)
        if not data.get("confirm_overwrite"):
            return err("confirmation_required", "Set confirm_overwrite=true")
        archive = data.get("archive")
        archive_b64 = data.get("archive_b64")
        path: Path | None = None
        if archive_b64:
            BACKUP_DIR.mkdir(parents=True, exist_ok=True)
            path = BACKUP_DIR / f"restore-upload-{uuid.uuid4().hex[:10]}.zip"
            try:
                path.write_bytes(base64.b64decode(str(archive_b64)))
            except Exception:
                return err("corrupt_archive", "Could not decode archive_b64")
        elif archive:
            path = ASSISTANT_ROOT / str(archive)
            if not path.is_file():
                # Also accept absolute paths under backups dir
                alt = Path(str(archive))
                if alt.is_file() and str(alt.resolve()).startswith(str(BACKUP_DIR.resolve())):
                    path = alt
                else:
                    return err("not_found", "Archive not found", status=404)
        else:
            return err("archive_required", "archive or archive_b64 required")
        dest = lemo.app_db.path
        with zipfile.ZipFile(path) as zf:
            for name in zf.namelist():
                if name.endswith("lemo-app.sqlite"):
                    dest.write_bytes(zf.read(name))
                    break
            else:
                return err("corrupt_archive", "No lemo-app.sqlite in archive")
        return ok({"restored": True, "archive": str(path)})

    async def ops_reindex(_: Request) -> JSONResponse:
        if not lemo.health.framework_reachable():
            return err("framework_unreachable", "Cannot reindex")
        report = lemo.ingest.ingest(str(lemo.health.framework_path), full_rebuild=False)
        return ok({"job": "reindex", "status": "completed", "report": report.to_dict()})

    async def ops_update_check(request: Request) -> JSONResponse:
        data = await read_json(request)
        preview = lemo.updates.preview(
            from_tag=str(data.get("from_tag", "unpinned")),
            to_tag=str(data.get("to_tag", "unpinned")),
            framework_root=lemo.health.framework_path,
        )
        return ok(preview.to_dict())

    async def products_list(request: Request) -> JSONResponse:
        sid = request.path_params["session_id"]
        rows = lemo.app_db.conn.execute(
            "SELECT * FROM product_bindings WHERE session_id=?", (sid,)
        ).fetchall()
        return ok({"products": [dict(r) for r in rows]})

    async def products_add(request: Request) -> JSONResponse:
        from lemo.application.repo_evidence.url_detect import detect_remote_repo_url

        sid = request.path_params["session_id"]
        data = await read_json(request)
        from datetime import datetime, timezone

        name = str(
            data.get("product_name")
            or data.get("name")
            or data.get("label")
            or "product"
        ).strip()
        repo_path = data.get("repo_path") or data.get("path")
        probe = " ".join(str(x) for x in (name, repo_path) if x)
        if detect_remote_repo_url(probe, None):
            return err(
                "remote_url_refused",
                "Remote repository URLs are refused; bind a local path only.",
                status=400,
            )
        pid = str(uuid.uuid4())
        now = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
        lemo.app_db.conn.execute(
            """
            INSERT INTO product_bindings(id, session_id, product_name, repo_path, created_at)
            VALUES (?,?,?,?,?)
            """,
            (pid, sid, name, repo_path, now),
        )
        lemo.app_db.conn.commit()
        return ok({"id": pid, "product_name": name}, status=201)

    async def confidential_toggle(request: Request) -> JSONResponse:
        oid = request.path_params["output_id"]
        data = await read_json(request)
        return ok(
            {
                "output_id": oid,
                "confidential": bool(data.get("confidential", True)),
                "note": "Sensitivity flag recorded in response; INDEX update optional.",
            }
        )

    async def pins_list(request: Request) -> JSONResponse:
        sid = request.path_params["session_id"]
        rows = lemo.app_db.conn.execute(
            "SELECT * FROM pins WHERE session_id=? AND pinned=1", (sid,)
        ).fetchall()
        return ok({"pins": [dict(r) for r in rows]})

    async def pins_mutate(request: Request) -> JSONResponse:
        sid = request.path_params["session_id"]
        data = await read_json(request)
        from datetime import datetime, timezone

        ref = str(
            data.get("concept_ref")
            or data.get("concept")
            or data.get("label")
            or ""
        ).strip()
        if not ref:
            return err("concept_required", "concept_ref or concept required")
        pin = bool(data.get("pinned", True))
        now = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
        pid = str(uuid.uuid4())
        lemo.app_db.conn.execute(
            """
            INSERT INTO pins(id, session_id, concept_ref, pinned, created_at)
            VALUES (?,?,?,?,?)
            """,
            (pid, sid, ref, 1 if pin else 0, now),
        )
        lemo.app_db.conn.commit()
        return ok({"id": pid, "concept_ref": ref, "pinned": pin})

    async def find_in_output(request: Request) -> JSONResponse:
        oid = request.path_params["output_id"]
        q = request.query_params.get("q", "")
        store = lemo.deliverables.outputs
        for e in store.load_index():
            if e.id != oid:
                continue
            p = ASSISTANT_ROOT / e.path_md if e.path_md else None
            if p and p.is_file():
                text = p.read_text(encoding="utf-8")
                matches: list[dict[str, Any]] = []
                line_numbers: list[int] = []
                for i, line in enumerate(text.splitlines(), 1):
                    if q and q in line:
                        line_numbers.append(i)
                        matches.append(
                            {
                                "line": i,
                                "excerpt": line.strip()[:240],
                            }
                        )
                        if len(matches) >= 50:
                            break
                return ok(
                    {
                        "query": q,
                        "line_numbers": line_numbers,
                        "matches": matches,
                    }
                )
        return err("not_found", "Output not found", status=404)

    async def export_pdf(request: Request) -> JSONResponse:
        oid = request.path_params["output_id"]
        store = lemo.deliverables.outputs
        for e in store.load_index():
            if e.id != oid:
                continue
            p = ASSISTANT_ROOT / e.path_md if e.path_md else None
            body = p.read_text(encoding="utf-8") if p and p.is_file() else ""
            title = html.escape(e.title or oid)
            safe_body = html.escape(body[:200000])
            out = ASSISTANT_ROOT / "outputs" / "exports" / f"{oid}.print.html"
            out.parent.mkdir(parents=True, exist_ok=True)
            assert_framework_readonly(out, lemo.health.framework_path)
            doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8"/>
  <title>{title}</title>
  <style>
    body {{ font-family: system-ui, sans-serif; margin: 2rem; color: #111; }}
    .brand {{ font-size: 0.85rem; color: #555; margin-bottom: 1.5rem; }}
    article pre {{ white-space: pre-wrap; font-family: ui-monospace, monospace; font-size: 0.9rem; }}
    @media print {{
      body {{ margin: 1rem; }}
      .brand {{ color: #333; }}
    }}
  </style>
</head>
<body>
  <p class="brand">Lemo — framework-grounded export (assistant outputs; not framework redistribution)</p>
  <h1>{title}</h1>
  <article><pre>{safe_body}</pre></article>
</body>
</html>
"""
            out.write_text(doc, encoding="utf-8")
            return ok(
                {
                    "format": "print_html",
                    "path": str(out.relative_to(ASSISTANT_ROOT)),
                }
            )
        return err("not_found", "Output not found", status=404)

    async def attachments_list(request: Request) -> JSONResponse:
        sid = request.path_params["session_id"]
        rows = lemo.app_db.conn.execute(
            "SELECT id, session_id, filename, mime, path, label, created_at FROM attachments WHERE session_id=? ORDER BY created_at DESC",
            (sid,),
        ).fetchall()
        return ok({"attachments": [dict(r) for r in rows]})

    async def attachments_post(request: Request) -> JSONResponse:
        sid = request.path_params["session_id"]
        filename = "evidence.txt"
        mime = None
        content_text: str | None = None
        content_bytes: bytes | None = None
        ctype = (request.headers.get("content-type") or "").lower()
        if "multipart/form-data" in ctype:
            form = await request.form()
            upload = form.get("file") or form.get("attachment")
            if upload is None:
                return err("file_required", "multipart field 'file' required")
            filename = str(getattr(upload, "filename", None) or form.get("filename") or "evidence.txt")
            mime = getattr(upload, "content_type", None)
            raw = await upload.read()  # type: ignore[union-attr]
            content_bytes = raw if isinstance(raw, (bytes, bytearray)) else bytes(raw)
        else:
            data = await read_json(request)
            filename = str(data.get("filename", "evidence.txt"))
            mime = data.get("mime")
            if data.get("content_b64"):
                import base64

                try:
                    content_bytes = base64.b64decode(str(data["content_b64"]))
                except Exception:
                    return err("corrupt_content", "Could not decode content_b64")
            else:
                content_text = str(data.get("content", ""))
        suffix = Path(filename).suffix.lower()
        if suffix and suffix not in ALLOWED_ATTACHMENT_SUFFIX:
            return err("attachment_refused", f"Suffix {suffix} not allowlisted")
        ATTACHMENTS_DIR.mkdir(parents=True, exist_ok=True)
        aid = str(uuid.uuid4())
        dest = ATTACHMENTS_DIR / f"{aid}{suffix or '.txt'}"
        if content_bytes is not None:
            dest.write_bytes(content_bytes)
        else:
            dest.write_text(content_text or "", encoding="utf-8")
        from datetime import datetime, timezone

        now = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
        lemo.app_db.conn.execute(
            """
            INSERT INTO attachments(id, session_id, filename, mime, path, label, created_at)
            VALUES (?,?,?,?,?,?,?)
            """,
            (aid, sid, filename, mime, str(dest), "user_provided", now),
        )
        lemo.app_db.conn.commit()
        return ok(
            {"id": aid, "filename": filename, "label": "user_provided"},
            status=201,
        )

    async def compare_artefacts(request: Request) -> JSONResponse:
        cid = request.path_params["context_id"]
        left = request.query_params.get("left")
        right = request.query_params.get("right")
        if not left or not right:
            return err("ids_required", "left and right query params required")
        store: OutputsFsStore = lemo.deliverables.outputs
        left_data = _load_output_json(store, left)
        right_data = _load_output_json(store, right)
        if left_data is None or right_data is None:
            return err("not_found", "One or both artefacts not in outputs INDEX", status=404)
        ls = _gap_summary(left_data)
        rs = _gap_summary(right_data)
        diff = {
            "title": {"left": ls["title"], "right": rs["title"], "equal": ls["title"] == rs["title"]},
            "covered_count": {
                "left": ls["covered_count"],
                "right": rs["covered_count"],
                "delta": rs["covered_count"] - ls["covered_count"],
            },
            "gaps_count": {
                "left": ls["gaps_count"],
                "right": rs["gaps_count"],
                "delta": rs["gaps_count"] - ls["gaps_count"],
            },
        }
        return ok(
            {
                "context_id": cid,
                "left": left,
                "right": right,
                "left_summary": ls,
                "right_summary": rs,
                "diff": diff,
            }
        )

    async def skill_invoke(request: Request) -> JSONResponse:
        sid = request.path_params["session_id"]
        skill_id = request.path_params["skill_id"]
        if conv.get_session(sid) is None:
            return err("session_not_found", "Session not found", status=404)
        cap = lemo.capabilities.get("skill_invoke")
        if cap is not None and not cap.enabled:
            refuse = lemo.capabilities.refuse("skill_invoke") or {}
            return ok(
                {
                    "outcome": "refused",
                    "skill_id": skill_id,
                    "session_id": sid,
                    "steps_done": [],
                    "refuse": refuse,
                    "next_hint": None,
                }
            )
        skill = lemo.skills.get(skill_id)
        if skill is None:
            return ok(
                {
                    "outcome": "refused",
                    "skill_id": skill_id,
                    "session_id": sid,
                    "steps_done": [],
                    "refuse": {
                        "code": "unknown_skill",
                        "message": f"Unknown skill: {skill_id}",
                    },
                    "next_hint": None,
                }
            )
        try:
            result = conv.invoke_skill_microflow(sid, skill)
        except KeyError:
            return err("session_not_found", "Session not found", status=404)
        return ok(result)

    async def notify_complete(request: Request) -> JSONResponse:
        sid = request.path_params["session_id"]
        data = await read_json(request)
        flag = 1 if data.get("notify_on_complete") else 0
        lemo.app_db.conn.execute(
            "UPDATE client_sessions SET notify_on_complete=? WHERE id=?",
            (flag, sid),
        )
        lemo.app_db.conn.commit()
        return ok({"session_id": sid, "notify_on_complete": bool(flag)})

    def _route(path: str, handler: Callable[..., Any], methods: list[str]) -> list[Route]:
        out = [Route(path, handler, methods=methods)]
        if not path.startswith("/v1"):
            out.append(Route(f"/v1{path}", handler, methods=methods))
        return out

    routes: list[Route] = []
    for r in _route("/health", health, ["GET"]):
        routes.append(r)
    for r in _route("/disclosure", disclosure, ["GET"]):
        routes.append(r)
    for r in _route("/diagnostics", diagnostics, ["GET"]):
        routes.append(r)
    for r in _route("/setup", setup_get, ["GET"]):
        routes.append(r)

    session_routes = [
        ("/sessions", create_session, ["POST"]),
        ("/sessions", list_sessions, ["GET"]),
        ("/sessions/{session_id}", get_session, ["GET"]),
        ("/sessions/{session_id}/messages", post_message, ["POST"]),
        ("/sessions/{session_id}/scope", post_scope, ["POST"]),
        ("/sessions/{session_id}/presentation_level", post_presentation, ["POST"]),
        ("/sessions/{session_id}/memory", get_memory, ["GET"]),
        ("/sessions/{session_id}/split", get_split, ["GET"]),
        ("/sessions/{session_id}/unknowns", get_unknowns, ["GET"]),
        ("/sessions/{session_id}/unknowns/{uid}", post_unknown, ["POST"]),
        ("/sessions/{session_id}/map", get_map, ["GET"]),
        ("/sessions/{session_id}/repo_path", post_repo_path, ["POST"]),
        ("/sessions/{session_id}/events", session_events, ["GET"]),
        ("/sessions/{session_id}/agent_packet", get_agent_packet, ["GET"]),
        ("/sessions/{session_id}/spine", get_spine, ["GET"]),
        ("/sessions/{session_id}/cursor-handoff", cursor_handoff, ["POST"]),
        ("/sessions/{session_id}/attachments", attachments_list, ["GET"]),
        ("/sessions/{session_id}/attachments", attachments_post, ["POST"]),
        ("/sessions/{session_id}/journeys/advance", journey_advance, ["POST"]),
        ("/sessions/{session_id}/products", products_list, ["GET"]),
        ("/sessions/{session_id}/products", products_add, ["POST"]),
        ("/sessions/{session_id}/pins", pins_list, ["GET"]),
        ("/sessions/{session_id}/pins", pins_mutate, ["POST"]),
        ("/sessions/{session_id}/skills/{skill_id}/invoke", skill_invoke, ["POST"]),
        ("/sessions/{session_id}/notify", notify_complete, ["POST"]),
    ]
    for path, handler, methods in session_routes:
        routes.extend(_route(path, handler, methods))

    fw_routes = [
        ("/explain", explain_post_fixed, ["POST"]),
        ("/search", search_post, ["POST"]),
        ("/catalogue", catalogue_get, ["GET"]),
        ("/catalogue/{concept_id}/related", catalogue_related, ["GET"]),
        ("/skills/discover", skills_discover, ["POST"]),
        ("/capabilities", capabilities_get, ["GET"]),
        ("/deliverables/generate", deliverable_generate, ["POST"]),
        ("/deliverables/validate", deliverable_validate, ["POST"]),
        ("/outputs", outputs_list, ["GET"]),
        ("/outputs/{output_id}", outputs_get, ["GET"]),
        ("/outputs/{output_id}/export.pdf", export_pdf, ["POST"]),
        ("/outputs/{output_id}/confidential", confidential_toggle, ["POST"]),
        ("/outputs/{output_id}/find", find_in_output, ["GET"]),
        ("/framework/passage", framework_passage, ["GET"]),
        ("/glossary/{term}", glossary_term, ["GET"]),
        ("/templates", templates_list, ["GET"]),
        ("/templates/{template_id}/start", template_start, ["POST"]),
        ("/contexts", contexts_list, ["GET"]),
        ("/contexts", contexts_create, ["POST"]),
        ("/contexts/{context_id}", contexts_get, ["GET"]),
        ("/contexts/{context_id}", contexts_patch, ["PATCH"]),
        ("/contexts/{context_id}", contexts_delete, ["DELETE"]),
        ("/contexts/{context_id}/artefacts/compare", compare_artefacts, ["GET"]),
        ("/journeys", journeys_list, ["GET"]),
        ("/journeys/phase-01/start", journey_start_phase1, ["POST"]),
        ("/journeys/{phase}/start", journey_start, ["POST"]),
        ("/drafts", drafts_list, ["GET"]),
        ("/drafts", drafts_upsert, ["POST"]),
        ("/audit/egress", audit_egress, ["GET"]),
        ("/feedback", feedback_post, ["POST"]),
        ("/feedback/export", feedback_export, ["GET"]),
        ("/packets/import", packets_import, ["POST"]),
        ("/backup", backup_create, ["POST"]),
        ("/backup/restore", backup_restore, ["POST"]),
        ("/ops/reindex", ops_reindex, ["POST"]),
        ("/ops/update-check", ops_update_check, ["POST"]),
    ]
    for path, handler, methods in fw_routes:
        routes.extend(_route(path, handler, methods))

    llm_routes = [
        ("/settings/llm/presets", llm_presets, ["GET"]),
        ("/settings/llm/profiles", llm_profiles_list, ["GET"]),
        ("/settings/llm/profiles", llm_profile_create, ["POST"]),
        ("/settings/llm/profiles/{profile_id}", llm_profile_update, ["PUT"]),
        ("/settings/llm/profiles/{profile_id}", llm_profile_delete, ["DELETE"]),
        ("/settings/llm/lane", llm_lane, ["PUT"]),
        ("/settings/llm/active", llm_active, ["PUT"]),
        ("/settings/llm/profiles/{profile_id}/test", llm_test, ["POST"]),
        ("/settings/llm/templates/{preset}", llm_template, ["GET"]),
        ("/settings/llm/paste", llm_paste, ["POST"]),
        ("/settings/llm/profiles/{profile_id}/export", llm_export, ["GET"]),
        ("/settings/llm/cursor/snippet", llm_cursor_snippet, ["GET"]),
    ]
    for path, handler, methods in llm_routes:
        routes.extend(_route(path, handler, methods))

    async def palette_actions(_: Request) -> JSONResponse:
        return ok(
            {
                "actions": [
                    {"id": "new_session", "label": "New session", "path": "POST /sessions"},
                    {"id": "open_settings", "label": "Open Model / subscriptions", "ui": "settings"},
                    {"id": "generate_gap", "label": "Generate Gap Analysis", "path": "POST /deliverables/generate"},
                    {"id": "browse_catalogue", "label": "Browse catalogue", "path": "GET /catalogue"},
                    {"id": "discover_skills", "label": "Discover skills", "path": "POST /skills/discover"},
                    {"id": "open_outputs", "label": "Outputs library", "path": "GET /outputs"},
                    {"id": "cursor_handoff", "label": "Continue in Cursor", "path": "POST /sessions/{id}/cursor-handoff"},
                    {"id": "setup", "label": "First-run setup", "path": "GET /setup"},
                    {"id": "backup", "label": "Backup", "path": "POST /backup"},
                    {"id": "ops_reindex", "label": "Reindex", "path": "POST /ops/reindex"},
                ]
            }
        )

    for r in _route("/palette", palette_actions, ["GET"]):
        routes.append(r)

    return routes
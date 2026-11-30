"""010 hardening — stubs closed (SSE, compare, backup, packet, skills, journeys)."""

from __future__ import annotations

import zipfile
from unittest.mock import MagicMock

import pytest

pytest.importorskip("starlette")
pytest.importorskip("httpx")

from starlette.testclient import TestClient

from lemo.adapters.http_local.app import create_http_app
from lemo.adapters.sqlite.app_db import AppDatabase
from lemo.application.conversation.service import (
    ConversationService,
    reshape_prose_for_presentation,
)
from lemo.application.retrieval.paths import ASSISTANT_ROOT
from lemo.domain.grounding.models import Claim, GroundingResult
from lemo.main import create_app


@pytest.fixture()
def client(tmp_path):
    lemo = create_app(app_db_path=str(tmp_path / "app.sqlite"))
    return TestClient(create_http_app(lemo)), lemo


def _gap_result() -> GroundingResult:
    return GroundingResult(
        status="covered",
        claims=[
            Claim(text="Dimension 8 covers engineering standards.", kind="synthesis"),
            Claim(text="Phase 3 defines quality gates.", kind="synthesis"),
        ],
        gaps=["Ops readiness not evidenced"],
    )


def test_presentation_levels_change_shape():
    r = _gap_result()
    practice = reshape_prose_for_presentation(r, presentation_level="practice")
    executive = reshape_prose_for_presentation(r, presentation_level="executive")
    diagram = reshape_prose_for_presentation(r, presentation_level="diagram")
    checklist = reshape_prose_for_presentation(r, presentation_level="checklist")
    working = reshape_prose_for_presentation(r, presentation_level="working_document")

    assert len(executive) < len(working)
    assert executive.strip().startswith("Executive")
    assert "```mermaid" in diagram
    assert "1." in checklist and "2." in checklist
    assert "## Grounded claims" in working
    assert "Covered by the framework" in practice


def test_presentation_abstain_unchanged():
    r = GroundingResult(status="abstain", abstain_reason="No matching passages.")
    base = reshape_prose_for_presentation(r, presentation_level=None)
    exec_ = reshape_prose_for_presentation(r, presentation_level="executive")
    assert base == exec_
    assert "No matching passages" in base


def test_session_events_sse(client):
    http, _ = client
    sid = http.post("/sessions", json={"situation": "Explain Dimension 1"}).json()["id"]
    res = http.get(f"/sessions/{sid}/events")
    assert res.status_code == 200
    assert res.headers["content-type"].startswith("text/event-stream")
    body = res.text
    assert "event: status" in body
    assert "retrieving" in body
    assert "grounding" in body
    assert "heartbeat" in body or "final" in body


def test_session_events_simulate_turn(client):
    http, _ = client
    sid = http.post("/sessions", json={"situation": "What is Dimension 1?"}).json()["id"]
    res = http.get(f"/sessions/{sid}/events?simulate_turn=1")
    assert res.status_code == 200
    assert "event: final" in res.text
    assert "prose" in res.text or "status" in res.text


def test_session_events_generate_flow_phases(client):
    http, _ = client
    sid = http.post("/sessions", json={}).json()["id"]
    res = http.get(f"/sessions/{sid}/events?flow=generate&simulate_turn=0")
    assert res.status_code == 200
    body = res.text
    assert "synthesizing" in body
    assert "validating" in body


def test_presentation_level_executive_vs_working_http(client):
    http, _ = client
    sid = http.post("/sessions", json={}).json()["id"]
    text = "What is Dimension 1 and Phase 2 planning?"
    http.post(
        f"/sessions/{sid}/presentation_level",
        json={"presentation_level": "executive"},
    )
    exec_turn = http.post(f"/sessions/{sid}/messages", json={"text": text})
    assert exec_turn.status_code == 200
    exec_body = exec_turn.json()["assistant"]["text"]
    if exec_turn.json().get("coverage_status") != "abstain":
        assert exec_body.strip().startswith("Executive")

    sid2 = http.post("/sessions", json={}).json()["id"]
    http.post(
        f"/sessions/{sid2}/presentation_level",
        json={"presentation_level": "working_document"},
    )
    work_turn = http.post(f"/sessions/{sid2}/messages", json={"text": text})
    assert work_turn.status_code == 200
    work_body = work_turn.json()["assistant"]["text"]
    if work_turn.json().get("coverage_status") != "abstain":
        assert "Working document" in work_body or "## Grounded claims" in work_body
        assert len(work_body) >= len(exec_body)


def test_compare_missing_artefacts_404(client):
    http, _ = client
    ctx = http.post("/contexts", json={"name": "Compare ctx"}).json()["id"]
    res = http.get(
        f"/contexts/{ctx}/artefacts/compare",
        params={
            "left": "00000000-0000-0000-0000-000000000001",
            "right": "00000000-0000-0000-0000-000000000002",
        },
    )
    assert res.status_code == 404


def test_compare_real_gaps_when_index_has_pair(client):
    http, lemo = client
    store = lemo.deliverables.outputs
    entries = store.load_index()
    gaps = [e for e in entries if e.type == "gap_analysis"]
    if len(gaps) < 2:
        pytest.skip("Need two gap_analysis outputs in INDEX")
    left, right = gaps[0].id, gaps[1].id
    ctx = http.post("/contexts", json={"name": "Compare ctx"}).json()["id"]
    res = http.get(
        f"/contexts/{ctx}/artefacts/compare",
        params={"left": left, "right": right},
    )
    assert res.status_code == 200
    body = res.json()
    assert "diff" in body
    assert "covered_count" in body["diff"]
    assert body.get("comparison") != "structured_stub"


def test_packet_import_corrupt_refuse(client):
    http, _ = client
    res = http.post("/packets/import", json={"noise_only": True})
    assert res.status_code == 400
    assert res.json().get("code") == "corrupt_packet"


def test_packet_import_accepts_handoff(client):
    http, _ = client
    res = http.post("/packets/import", json={"handoff": "continue_in_cursor"})
    assert res.status_code == 200
    assert res.json().get("imported") is True


def test_backup_zip_contains_sqlite(client, tmp_path):
    http, lemo = client
    # ensure DB file exists on disk
    lemo.app_db.conn.commit()
    res = http.post("/backup")
    assert res.status_code == 201
    rel = res.json()["archive"]
    archive = ASSISTANT_ROOT / rel
    assert archive.is_file()
    with zipfile.ZipFile(archive) as zf:
        names = zf.namelist()
        assert "lemo-app.sqlite" in names
        assert not any("framework" in n for n in names)


def test_skill_unknown_refuse(client):
    http, _ = client
    sid = http.post("/sessions", json={}).json()["id"]
    res = http.post(f"/sessions/{sid}/skills/does-not-exist/invoke", json={})
    assert res.status_code == 200
    body = res.json()
    assert body.get("outcome") == "refused"
    assert body.get("refuse", {}).get("code") == "unknown_skill"


def test_skill_invoke_known(client):
    http, _ = client
    sid = http.post("/sessions", json={}).json()["id"]
    res = http.post(
        f"/sessions/{sid}/skills/skill-codebase-current-state/invoke",
        json={},
    )
    assert res.status_code == 200
    body = res.json()
    assert body["session_id"] == sid
    assert body.get("outcome") == "step_completed"
    assert len(body.get("steps_done") or []) >= 1


def test_journey_phase_03_start(client):
    http, _ = client
    res = http.post("/journeys/phase-03/start", json={})
    assert res.status_code == 201
    body = res.json()
    assert body["journey_key"] == "phase-03-design-solution"
    assert body.get("session_id")


def test_export_print_html_format(client):
    http, lemo = client
    store = lemo.deliverables.outputs
    entries = store.load_index()
    if not entries:
        pytest.skip("No outputs in INDEX")
    oid = entries[0].id
    res = http.post(f"/outputs/{oid}/export.pdf")
    assert res.status_code == 200
    assert res.json().get("format") == "print_html"


def test_llm_polish_skipped_on_abstain(tmp_path):
    db = AppDatabase(str(tmp_path / "t.sqlite"))
    llm = MagicMock()
    llm.get_lane.return_value = "api_profile"
    llm.get_active_profile_id.return_value = "profile-1"
    svc = ConversationService(db, llm=llm)
    result = GroundingResult(status="abstain", abstain_reason="No passages.")
    prose = "I can't ground a confident answer yet.\n\nNo passages."
    out = svc._maybe_polish_prose(prose, result, session_id="sess")
    assert out == prose
    llm.polish_grounded_prose.assert_not_called()


def test_grounded_view_presentation_in_http_message(client):
    http, _ = client
    sid = http.post("/sessions", json={}).json()["id"]
    http.post(
        f"/sessions/{sid}/presentation_level",
        json={"presentation_level": "checklist"},
    )
    turn = http.post(
        f"/sessions/{sid}/messages",
        json={"text": "What is Dimension 1?", "presentation_level": "checklist"},
    )
    assert turn.status_code == 200
    text = turn.json()["assistant"]["text"]
    if turn.json()["coverage_status"] != "abstain":
        assert "Checklist" in text or "1." in text
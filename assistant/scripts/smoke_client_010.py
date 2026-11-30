#!/usr/bin/env python3
"""010 HTTP smoke — in-process TestClient (PYTHONPATH=src)."""

from __future__ import annotations

import sys
import tempfile
from pathlib import Path

from starlette.testclient import TestClient

from lemo.adapters.http_local.app import create_http_app
from lemo.main import create_app


def check(label: str, ok: bool, detail: str = "") -> bool:
    status = "PASS" if ok else "FAIL"
    line = f"{status} {label}"
    if detail:
        line = f"{line} — {detail}"
    print(line)
    return ok


def main() -> int:
    import time

    started = time.perf_counter()
    ok_all = True
    with tempfile.TemporaryDirectory() as tmp:
        db = Path(tmp) / "app.sqlite"
        lemo = create_app(app_db_path=str(db))
        http = TestClient(create_http_app(lemo))

        res = http.get("/health")
        body = res.json() if res.status_code == 200 else {}
        ok_all &= check(
            "health",
            res.status_code == 200 and body.get("http_adapter") == "http_local",
        )

        res = http.post("/sessions", json={})
        ok_all &= check("create session", res.status_code == 201 and "id" in res.json())
        sid = res.json().get("id", "")

        res = http.post(f"/sessions/{sid}/messages", json={"text": "Dimension 2 and Phase 1 planning"})
        ok_all &= check("message", res.status_code == 200 and "assistant" in res.json())

        res = http.post(f"/sessions/{sid}/scope", json={"action": "accept"})
        ok_all &= check(
            "scope accept",
            res.status_code == 200 and res.json().get("scope_state") == "accepted",
        )

        res = http.get(f"/sessions/{sid}/memory")
        ok_all &= check("memory", res.status_code == 200 and "scope_state" in res.json())

        res = http.get(f"/sessions/{sid}/map")
        body = res.json() if res.status_code == 200 else {}
        ok_all &= check(
            "map",
            res.status_code == 200 and body.get("invented_scores_forbidden") is True,
        )

        res = http.get("/setup")
        ok_all &= check("setup", res.status_code == 200 and "checks" in res.json())

        res = http.get("/palette")
        actions = res.json().get("actions") if res.status_code == 200 else []
        ok_all &= check(
            "palette",
            res.status_code == 200 and any(a.get("id") == "generate_gap" for a in actions),
        )

        session_row = http.get(f"/sessions/{sid}")
        situation = ""
        if session_row.status_code == 200:
            situation = (
                session_row.json().get("session", {}).get("situation") or ""
            )
        if not situation:
            situation = "Dimension 2 and Phase 1 planning"

        res = http.post(
            "/deliverables/generate",
            json={
                "type": "gap_analysis",
                "situation": situation,
                "session_id": sid,
            },
        )
        gen_body = res.json() if res.status_code == 200 else {}
        gen_ok = False
        gen_detail = f"HTTP {res.status_code}"
        if res.status_code == 200:
            if gen_body.get("deliverable_id") or gen_body.get("deliverable", {}).get("id"):
                gen_ok = True
                gen_detail = "deliverable created"
            elif gen_body.get("code") or gen_body.get("refuse"):
                gen_ok = True
                code = gen_body.get("code") or gen_body.get("refuse", {}).get("code", "refuse")
                gen_detail = f"honest refuse ({code})"
            elif gen_body.get("artefact", {}).get("id"):
                gen_ok = True
                gen_detail = "artefact linked"
        ok_all &= check("generate gap_analysis", gen_ok, gen_detail)

        res = http.get("/outputs")
        out_body = res.json() if res.status_code == 200 else {}
        ok_all &= check(
            "outputs list",
            res.status_code == 200 and "entries" in out_body,
            f"count={out_body.get('count', '?')}",
        )

    elapsed = time.perf_counter() - started
    # SC-001 proxy: automated core path must finish well under 5 minutes
    ok_all &= check(
        "sc001 timing proxy",
        elapsed < 300,
        f"{elapsed:.2f}s",
    )
    return 1 if not ok_all else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:  # noqa: BLE001
        print(f"FAIL smoke — {exc}")
        sys.exit(1)
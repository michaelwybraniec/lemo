"""007 ship-gate seeded suite kinds — pytest is the v1 gate (clarify)."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from lemo.adapters.outputs_fs.store import OutputsFsStore  # noqa: E402
from lemo.application.capabilities.service import CapabilityService  # noqa: E402
from lemo.application.deliverables.service import DeliverableService  # noqa: E402
from lemo.application.diagnostics.service import assert_framework_readonly  # noqa: E402
from lemo.domain.grounding.policy import GroundingService  # noqa: E402
from lemo.main import create_app  # noqa: E402


def test_ship_gate_retrieval_grounding_abstain(tmp_path: Path) -> None:
    app = create_app(
        index_dir=str(tmp_path / "index"),
        app_db_path=str(tmp_path / "app.sqlite"),
        framework_path=str(tmp_path),
    )
    try:
        # retrieval kind — empty index is a valid degraded outcome
        hits = app.retrieval.search("twelve dimensions", top_k=3)
        assert isinstance(hits, list)

        grounding = GroundingService(retrieval=app.retrieval)
        # abstain / OOD style — empty index → abstain or partial
        gr = grounding.ground("completely unrelated quantum potatoes xyzzy")
        assert gr.status in ("abstain", "partial", "covered")

        # deliverable kind — refuse unsupported
        svc = DeliverableService(
            capabilities=CapabilityService(),
            outputs=OutputsFsStore(tmp_path / "outputs"),
        )
        refused = svc.generate(type="assessment", situation="x")
        assert refused["code"] == "unsupported_type"
        ok = svc.generate(
            type="gap_analysis",
            situation="understand current state",
            options={"write": False, "framework_version": "test"},
        )
        assert ok["deliverable"]["type"] == "gap_analysis"
        assert ok["validation"]["ok"] is True

        # 008 US1 — remote URL without local path refuses
        remote = svc.generate(
            type="gap_analysis",
            situation="Assess https://github.com/example/repo for markets",
            options={"write": True},
        )
        assert remote["code"] == "remote_repo_url_without_path"
    finally:
        app.retrieval.close()
        app.app_db.close()


def test_ship_gate_security_framework_write_deny(tmp_path: Path) -> None:
    fw = tmp_path / "framework"
    fw.mkdir()
    with pytest.raises(PermissionError, match="framework_readonly"):
        assert_framework_readonly(fw / "hack.md", fw)

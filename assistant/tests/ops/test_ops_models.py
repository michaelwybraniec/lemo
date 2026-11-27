"""Ops domain + diagnostics/update stubs (007 foundational)."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from lemo.application.diagnostics.service import DiagnosticsService  # noqa: E402
from lemo.application.updates.service import UpdateService  # noqa: E402
from lemo.domain.ops.models import (  # noqa: E402
    InstallationRecord,
    LocalModification,
    ManifestEntry,
    ReleaseManifest,
    UpdatePreview,
)
from lemo.main import create_app  # noqa: E402


def test_ops_models_roundtrip() -> None:
    m = ReleaseManifest(
        tag="v0.1.0",
        commit="abc",
        generated_at="2026-11-27T00:00:00Z",
        entries=[ManifestEntry(path="overview/x.md", content_hash="h1")],
    )
    assert ReleaseManifest.from_dict(m.to_dict()).tag == "v0.1.0"
    mod = LocalModification(path="a.md", change_type="modified", content_hash_local="x")
    assert LocalModification.from_dict(mod.to_dict()).change_type == "modified"
    preview = UpdatePreview(from_tag="v0.1.0", to_tag="v0.2.0", modifications=[mod])
    assert preview.to_dict()["requires_confirmation"] is True
    rec = InstallationRecord(
        app_version="0.2.0",
        framework_path="/framework",
        framework_tag="v0.1.0",
        framework_commit="abc",
        runtime="docker",
        os="macOS",
        arch="arm64",
    )
    assert rec.to_dict()["runtime"] == "docker"


def test_diagnostics_and_update_stubs(tmp_path: Path) -> None:
    app = create_app(
        index_dir=str(tmp_path / "index"),
        app_db_path=str(tmp_path / "app.sqlite"),
        framework_path=str(tmp_path),
    )
    try:
        assert app.diagnostics is not None
        assert app.updates is not None
        report = app.diagnostics.report()
        assert "framework_tag" in report
        assert "local_modifications" in report
        assert report["retention_policy"] == "keep-until-user-deletes"
        preview = app.updates.preview(from_tag="v0.1.0", to_tag="v0.2.0")
        assert preview.requires_confirmation is True
        assert app.updates.load_manifest("missing") is None
        empty_fw = tmp_path / "empty_fw"
        empty_fw.mkdir()
        assert (
            UpdateService(releases_dir=tmp_path / "releases").inventory(
                empty_fw, ReleaseManifest("t", "c", "now", [])
            )
            == []
        )
        # DiagnosticsService direct
        d = DiagnosticsService(health=app.health, framework_tag="v0.1.0")
        assert d.report()["framework_tag"] == "v0.1.0"
    finally:
        app.retrieval.close()
        app.app_db.close()

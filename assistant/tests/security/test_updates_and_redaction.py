"""Security / updates / confidential MCP redaction (007)."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from lemo.adapters.mcp_stdio.tools import McpToolHandlers, _mcp_index_entry  # noqa: E402
from lemo.adapters.outputs_fs.store import OutputsFsStore  # noqa: E402
from lemo.application.diagnostics.service import (  # noqa: E402
    DiagnosticsService,
    assert_framework_readonly,
)
from lemo.application.security.scrub import scrub_text  # noqa: E402
from lemo.application.updates.service import UpdateService, file_content_hash  # noqa: E402
from lemo.domain.deliverables.models import Deliverable  # noqa: E402
from lemo.domain.ops.models import ManifestEntry, ReleaseManifest  # noqa: E402
from lemo.main import create_app  # noqa: E402


def test_content_hash_inventory_and_preview(tmp_path: Path) -> None:
    fw = tmp_path / "framework"
    fw.mkdir()
    (fw / "a.md").write_text("hello", encoding="utf-8")
    (fw / "b.md").write_text("world", encoding="utf-8")
    ha = file_content_hash(fw / "a.md")
    hb = file_content_hash(fw / "b.md")
    releases = tmp_path / "releases"
    releases.mkdir()
    manifest = ReleaseManifest(
        tag="v0.1.0",
        commit="abc",
        generated_at="2026-11-27T00:00:00Z",
        entries=[
            ManifestEntry(path="a.md", content_hash=ha),
            ManifestEntry(path="b.md", content_hash="sha256:deadbeef"),
            ManifestEntry(path="gone.md", content_hash="sha256:x"),
        ],
    )
    (releases / "v0.1.0.json").write_text(
        json.dumps(manifest.to_dict()), encoding="utf-8"
    )
    (fw / "c.md").write_text("new", encoding="utf-8")

    svc = UpdateService(releases_dir=releases)
    mods = svc.inventory(fw, svc.load_manifest("v0.1.0"))  # type: ignore[arg-type]
    kinds = {m.path: m.change_type for m in mods}
    assert kinds["b.md"] == "modified"
    assert kinds["gone.md"] == "deleted"
    assert kinds["c.md"] == "added"
    assert "a.md" not in kinds

    preview = svc.preview(
        from_tag="v0.1.0", to_tag="v0.2.0", framework_root=fw
    )
    assert preview.requires_confirmation is True
    assert preview.backup_suggested is True
    assert svc.apply_forbidden_without_confirm()["code"] == "confirmation_required"


def test_scrub_and_framework_readonly(tmp_path: Path) -> None:
    assert "[REDACTED]" in scrub_text("api_key=sk-abcdefghijklmnopqrstuv")
    fw = tmp_path / "framework"
    fw.mkdir()
    with pytest.raises(PermissionError, match="framework_readonly"):
        assert_framework_readonly(fw / "x.md", fw)
    assert_framework_readonly(tmp_path / "outputs" / "x.json", fw)  # outside ok


def test_confidential_mcp_redaction(tmp_path: Path) -> None:
    store = OutputsFsStore(tmp_path / "outputs")
    for sens, did in (("internal", "pub1"), ("confidential", "sec1")):
        store.write_deliverable(
            Deliverable(
                id=did,
                type="gap_analysis",
                title="t",
                created_at="2026-11-27T00:00:00Z",
                framework_version="t",
                sensitivity=sens,
                generator_version="v0",
                sources=[{"path": "overview/x.md"}],
                body={"situation": "s", "gaps": [], "covered": [], "recommendations": []},
            ),
            markdown="# t\n",
            schema_id="assistant/schemas/deliverables/gap_analysis.schema.json",
        )
    app = create_app(
        index_dir=str(tmp_path / "index"),
        app_db_path=str(tmp_path / "app.sqlite"),
        framework_path=str(tmp_path),
        outputs_dir=str(tmp_path / "outputs"),
    )
    handlers = McpToolHandlers(
        health=app.health,
        retrieval=app.retrieval,
        explain=app.explain,
        deliverables=app.deliverables,
        diagnostics=DiagnosticsService(
            health=app.health, updates=app.updates, framework_tag="unpinned"
        ),
    )
    try:
        idx = handlers.outputs_index()
        by_id = {e["id"]: e for e in idx["entries"]}
        assert "path_json" in by_id["pub1"]
        assert by_id["sec1"] == {
            "id": "sec1",
            "type": "gap_analysis",
            "sensitivity": "confidential",
        }
        assert "path_json" not in by_id["sec1"]
        assert idx["confidential_mcp_policy"] == "redact"
        diag = handlers.diagnostics_tool()
        assert diag["update_channel"] == "release_tags"
        assert _mcp_index_entry({"id": "x", "sensitivity": "public", "title": "t"})[
            "title"
        ] == "t"
    finally:
        app.retrieval.close()
        app.app_db.close()

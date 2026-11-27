"""Export path guard — never write under framework/presentation."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from lemo.adapters.outputs_fs.store import OutputsFsStore  # noqa: E402
from lemo.domain.deliverables.models import Deliverable  # noqa: E402


def test_assert_allowed_rejects_outside_root(tmp_path: Path) -> None:
    store = OutputsFsStore(tmp_path / "outputs")
    with pytest.raises(PermissionError, match="export_path_forbidden"):
        store.assert_allowed(tmp_path / "framework" / "x.json")


def test_write_under_outputs_ok(tmp_path: Path) -> None:
    store = OutputsFsStore(tmp_path / "outputs")
    d = Deliverable(
        id="abc",
        type="gap_analysis",
        title="t",
        created_at="2026-11-27T00:00:00Z",
        framework_version="t",
        sensitivity="internal",
        generator_version="v0",
        sources=[{"path": "overview/x.md"}],
        body={
            "situation": "s",
            "gaps": [],
            "covered": [],
            "recommendations": [],
        },
    )
    paths = store.write_deliverable(
        d, markdown="# t\n", schema_id="assistant/schemas/deliverables/gap_analysis.schema.json"
    )
    assert Path(paths["json"]).is_file()
    entries = store.load_index()
    assert len(entries) == 1
    store.write_deliverable(
        Deliverable(
            id="def",
            type="gap_analysis",
            title="t2",
            created_at="2026-11-27T00:00:01Z",
            framework_version="t",
            sensitivity="public",
            generator_version="v0",
            sources=[{"path": "overview/y.md"}],
            body={"situation": "s", "gaps": [], "covered": [], "recommendations": []},
        ),
        markdown="# t2\n",
        schema_id="assistant/schemas/deliverables/gap_analysis.schema.json",
    )
    assert len(store.load_index()) == 2

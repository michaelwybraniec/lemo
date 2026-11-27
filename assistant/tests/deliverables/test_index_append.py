"""INDEX.json is append-only — prior entries retained (T042)."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from lemo.adapters.outputs_fs.store import OutputsFsStore  # noqa: E402
from lemo.domain.deliverables.models import Deliverable  # noqa: E402


def _deliverable(did: str, title: str) -> Deliverable:
    return Deliverable(
        id=did,
        type="gap_analysis",
        title=title,
        created_at="2026-11-27T12:00:00Z",
        framework_version="test",
        sensitivity="internal",
        generator_version="v0",
        sources=[{"path": "overview/x.md"}],
        body={"situation": "s", "gaps": [], "covered": [], "recommendations": []},
    )


def test_index_append_retains_prior_entries(tmp_path: Path) -> None:
    store = OutputsFsStore(tmp_path / "outputs")
    schema = "assistant/schemas/deliverables/gap_analysis.schema.json"
    store.write_deliverable(_deliverable("one", "First"), markdown="# First\n", schema_id=schema)
    store.write_deliverable(_deliverable("two", "Second"), markdown="# Second\n", schema_id=schema)
    store.write_deliverable(_deliverable("three", "Third"), markdown="# Third\n", schema_id=schema)

    entries = store.load_index()
    assert [e.id for e in entries] == ["one", "two", "three"]
    assert all(e.type == "gap_analysis" for e in entries)

    raw = json.loads(store.index_path().read_text(encoding="utf-8"))
    assert len(raw["entries"]) == 3
    assert raw["entries"][0]["id"] == "one"
    assert raw["entries"][-1]["title"] == "Third"


def test_index_empty_when_missing(tmp_path: Path) -> None:
    store = OutputsFsStore(tmp_path / "outputs")
    assert store.load_index() == []

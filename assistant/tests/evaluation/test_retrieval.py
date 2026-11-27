"""US2 retrieval fixtures."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from lemo.application.retrieval.ingest import IngestService  # noqa: E402
from lemo.application.retrieval.paths import ASSISTANT_ROOT  # noqa: E402
from lemo.application.retrieval.search import RetrievalService  # noqa: E402

FRAMEWORK = ASSISTANT_ROOT.parent / "framework"
FIXTURE = ROOT / "docs" / "evaluation" / "ret-known-practice.json"


@pytest.fixture(scope="module")
def indexed(tmp_path_factory: pytest.TempPathFactory) -> Path:
    idx = tmp_path_factory.mktemp("index")
    if FRAMEWORK.is_dir():
        IngestService(index_dir=str(idx)).ingest(str(FRAMEWORK), full_rebuild=True)
    return idx


@pytest.mark.skipif(not FRAMEWORK.is_dir(), reason="framework/ not present")
def test_ret_known_practice(indexed: Path) -> None:
    data = json.loads(FIXTURE.read_text()) if FIXTURE.exists() else {
        "query": "agentic SDLC",
        "expect_path_substr": "agentic-sdlc",
    }
    svc = RetrievalService(index_dir=str(indexed))
    hits = svc.search(data["query"], top_k=8)
    assert hits, "expected retrieval hits"
    assert any(data["expect_path_substr"] in h.path for h in hits)
    assert hits[0].score_fused > 0


@pytest.mark.skipif(not FRAMEWORK.is_dir(), reason="framework/ not present")
def test_path_prefix_filter(indexed: Path) -> None:
    svc = RetrievalService(index_dir=str(indexed))
    hits = svc.search(
        "framework dimensions",
        filters={"path_prefix": "part-02"},
        top_k=8,
    )
    for h in hits:
        assert h.path.startswith("part-02") or "part-02" in h.path

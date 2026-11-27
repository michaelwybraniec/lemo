"""US1 ingest smoke (T015)."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "src"
sys.path.insert(0, str(SRC))

from lemo.application.retrieval.ingest import IngestService  # noqa: E402
from lemo.application.retrieval.paths import ASSISTANT_ROOT  # noqa: E402

FRAMEWORK = ASSISTANT_ROOT.parent / "framework"


@pytest.mark.skipif(not FRAMEWORK.is_dir(), reason="framework/ not present")
def test_ingest_upserts_chunks(tmp_path: Path) -> None:
    svc = IngestService(index_dir=str(tmp_path / "index"))
    report = svc.ingest(str(FRAMEWORK), full_rebuild=True)
    assert report.chunks_upserted > 0
    assert report.files_seen > 0
    assert report.embedding_model
    # sample provenance
    row = svc.store.all_chunks_with_embeddings()[0]
    assert row["path"]
    assert row["heading_path"]

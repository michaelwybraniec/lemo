"""US3 grounding fixtures."""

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
from lemo.domain.grounding.policy import GroundingService  # noqa: E402

FRAMEWORK = ASSISTANT_ROOT.parent / "framework"
EVAL = ROOT / "docs" / "evaluation"


@pytest.fixture(scope="module")
def gnd(tmp_path_factory: pytest.TempPathFactory) -> GroundingService:
    idx = tmp_path_factory.mktemp("index")
    if FRAMEWORK.is_dir():
        IngestService(index_dir=str(idx)).ingest(str(FRAMEWORK), full_rebuild=True)
    return GroundingService(retrieval=RetrievalService(index_dir=str(idx)))


@pytest.mark.skipif(not FRAMEWORK.is_dir(), reason="framework/ not present")
@pytest.mark.parametrize(
    "fixture_name",
    [
        "gnd-covered",
        "gnd-partial",
        "gnd-abstain-ood",
        "gnd-abstain-general-ask",
    ],
)
def test_grounding_fixtures(gnd: GroundingService, fixture_name: str) -> None:
    data = json.loads((EVAL / f"{fixture_name}.json").read_text())
    result = gnd.ground(data["query"])
    assert result.status == data["expect_status"], (fixture_name, result.to_dict())
    if result.status == "partial":
        assert result.gaps


@pytest.mark.skipif(not FRAMEWORK.is_dir(), reason="framework/ not present")
def test_gnd_no_invent(gnd: GroundingService) -> None:
    data = json.loads((EVAL / "gnd-no-invent.json").read_text())
    result = gnd.ground(data["query"])
    assert result.status == "abstain"
    for c in result.claims:
        if c.kind == "requirement":
            assert c.source_chunk_ids, "requirement without sources"

"""Inferred relationship labels must contain 'inferred'."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from lemo.adapters.catalogue_json.store import CatalogueJsonStore  # noqa: E402
from lemo.application.catalogue.service import CatalogueService  # noqa: E402
from lemo.application.retrieval.paths import ASSISTANT_ROOT  # noqa: E402

FRAMEWORK = ASSISTANT_ROOT.parent / "framework"


@pytest.mark.skipif(not FRAMEWORK.is_dir(), reason="framework/ missing")
def test_related_inferred_labels(tmp_path: Path) -> None:
    store = CatalogueJsonStore(tmp_path / "catalogue")
    svc = CatalogueService(store=store)
    svc.rebuild(framework_root=FRAMEWORK)
    # phase-01 should have inferred links to dims
    rels = svc.related("phase-01")
    inferred = [r for r in rels if r.provenance == "inferred"]
    assert inferred
    for r in inferred:
        assert "inferred" in r.label_for_ui.lower()

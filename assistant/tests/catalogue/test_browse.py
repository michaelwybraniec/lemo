"""Catalogue browse required fields."""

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
CATALOGUE = ASSISTANT_ROOT / "data" / "catalogue"


@pytest.fixture
def svc(tmp_path: Path) -> CatalogueService:
    store = CatalogueJsonStore(tmp_path / "catalogue")
    s = CatalogueService(store=store)
    if FRAMEWORK.is_dir():
        s.rebuild(framework_root=FRAMEWORK)
    return s


@pytest.mark.skipif(not FRAMEWORK.is_dir(), reason="framework/ missing")
def test_browse_returns_required_fields(svc: CatalogueService) -> None:
    concepts = svc.browse()
    assert concepts
    c = concepts[0]
    for key in ("id", "type", "label", "source_path"):
        assert getattr(c, key)
    assert c.manifest_kind


@pytest.mark.skipif(not CATALOGUE.joinpath("concepts.json").is_file(), reason="no rebuilt catalogue")
def test_browse_default_store_nonempty() -> None:
    svc = CatalogueService()
    assert svc.browse()

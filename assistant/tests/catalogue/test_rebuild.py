"""Catalogue rebuild from MANIFEST + 002."""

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
INSPECTION = ASSISTANT_ROOT / "docs" / "framework-inspection.md"


@pytest.mark.skipif(not FRAMEWORK.is_dir(), reason="framework/ missing")
@pytest.mark.skipif(not INSPECTION.is_file(), reason="002 inspection missing")
def test_rebuild_writes_concepts_with_manifest_kind(tmp_path: Path) -> None:
    store = CatalogueJsonStore(tmp_path / "catalogue")
    svc = CatalogueService(store=store)
    report = svc.rebuild(framework_root=FRAMEWORK)
    assert report.code is None or report.code != "seed_blocked"
    assert report.concepts > 0
    concepts = store.load_concepts()
    assert concepts
    sample = concepts[0]
    assert sample.source_path
    assert sample.manifest_kind
    assert sample.type
    # section maps to practice
    sections = [c for c in concepts if c.manifest_kind == "section"]
    assert sections
    assert all(c.type == "practice" for c in sections)


@pytest.mark.skipif(not FRAMEWORK.is_dir(), reason="framework/ missing")
@pytest.mark.skipif(not INSPECTION.is_file(), reason="002 inspection missing")
def test_rebuild_emits_explicit_and_inferred(tmp_path: Path) -> None:
    store = CatalogueJsonStore(tmp_path / "catalogue")
    svc = CatalogueService(store=store)
    svc.rebuild(framework_root=FRAMEWORK)
    rels = store.load_relationships()
    assert any(r.provenance == "explicit" for r in rels)
    inferred = [r for r in rels if r.provenance == "inferred"]
    assert inferred
    assert all("inferred" in r.label_for_ui.lower() for r in inferred)


def test_seed_blocked_without_inspection(tmp_path: Path) -> None:
    store = CatalogueJsonStore(tmp_path / "catalogue")
    svc = CatalogueService(store=store)
    # point inspection to missing file via rebuild_catalogue kwargs —
    # CatalogueService uses default inspection; call rebuild_catalogue directly
    from lemo.application.catalogue.rebuild import rebuild_catalogue

    _, _, report = rebuild_catalogue(
        framework_root=tmp_path / "fw",
        inspection_dir=tmp_path / "missing-inspection.md",
        inventory_dir=tmp_path / "missing-inventory",
    )
    assert report.code == "seed_blocked"

"""Skills discover — ranks curated only; never fabricates ids."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from lemo.adapters.catalogue_json.store import CatalogueJsonStore  # noqa: E402
from lemo.application.skills.service import SkillsService  # noqa: E402
from lemo.domain.catalogue.models import SkillEntry  # noqa: E402


def test_discover_subset_of_curated(tmp_path: Path) -> None:
    store_dir = tmp_path / "catalogue"
    store_dir.mkdir()
    skills = [
        {
            "id": "skill-agentic",
            "title": "Agentic SDLC adoption",
            "purpose": "Scope agentic delivery",
            "situations": ["adopting agentic SDLC", "AI agents into delivery"],
            "framework_refs": [{"path": "part-03-engineering-operating-model/07-agentic-sdlc.md"}],
            "evidence_only": True,
            "steps": [],
        },
        {
            "id": "skill-dimensions",
            "title": "Twelve dimensions scan",
            "purpose": "Organisational dimensions",
            "situations": ["organisational readiness", "dimension assessment"],
            "framework_refs": [{"path": "part-02-organizational-and-management/04-twelve-dimensions.md"}],
            "evidence_only": True,
            "steps": [],
        },
    ]
    (store_dir / "skills.json").write_text(json.dumps(skills), encoding="utf-8")
    (store_dir / "concepts.json").write_text("[]", encoding="utf-8")
    (store_dir / "relationships.json").write_text("[]", encoding="utf-8")

    svc = SkillsService(store=CatalogueJsonStore(store_dir))
    curated_ids = {s.id for s in svc.list()}
    found = svc.discover("adopting agentic SDLC with AI agents")
    assert found
    assert all(s.id in curated_ids for s in found)
    assert "skill-agentic" in {s.id for s in found}
    assert "skill-fabricated" not in {s.id for s in found}


def test_discover_never_creates_from_empty_situation(tmp_path: Path) -> None:
    store_dir = tmp_path / "catalogue"
    store_dir.mkdir()
    (store_dir / "skills.json").write_text(
        json.dumps(
            [
                {
                    "id": "skill-only",
                    "title": "Only skill",
                    "purpose": "Something specific xyzzy",
                    "situations": ["xyzzy niche"],
                    "framework_refs": [{"path": "overview/readme.md"}],
                    "evidence_only": True,
                }
            ]
        ),
        encoding="utf-8",
    )
    (store_dir / "concepts.json").write_text("[]", encoding="utf-8")
    (store_dir / "relationships.json").write_text("[]", encoding="utf-8")
    svc = SkillsService(store=CatalogueJsonStore(store_dir))
    assert svc.discover("completely unrelated quantum potatoes") == []


def test_discover_serializes_contract_fields_when_present(tmp_path: Path) -> None:
    store_dir = tmp_path / "catalogue"
    store_dir.mkdir()
    skills = [
        {
            "id": "skill-agentic",
            "title": "Agentic SDLC adoption",
            "purpose": "Scope agentic delivery",
            "situations": ["adopting agentic SDLC"],
            "framework_refs": [{"path": "part-03-engineering-operating-model/07-agentic-sdlc.md"}],
            "evidence_only": True,
            "implements_user_spec_slice": "Adopt agentic SDLC slice",
            "required_tools": [],
            "optional_tools": ["search_framework"],
            "steps": ["Interpret", "Propose"],
        }
    ]
    (store_dir / "skills.json").write_text(json.dumps(skills), encoding="utf-8")
    (store_dir / "concepts.json").write_text("[]", encoding="utf-8")
    (store_dir / "relationships.json").write_text("[]", encoding="utf-8")
    svc = SkillsService(store=CatalogueJsonStore(store_dir))
    found = svc.discover("adopting agentic SDLC")
    assert found
    d = found[0].to_dict()
    assert d["implements_user_spec_slice"] == "Adopt agentic SDLC slice"
    assert d["required_tools"] == []
    assert "search_framework" in d["optional_tools"]


def test_discover_default_catalogue_ids_are_curated() -> None:
    svc = SkillsService()
    curated = {s.id for s in svc.list()}
    assert curated
    found = svc.discover("implementation roadmap phased transformation")
    assert all(s.id in curated for s in found)
    for s in found:
        assert isinstance(s, SkillEntry)
        assert s.framework_refs

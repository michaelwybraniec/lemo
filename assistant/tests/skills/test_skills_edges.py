"""SkillsService edge paths — validate failures, file load, get, retrieval boost."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from lemo.adapters.catalogue_json.store import CatalogueJsonStore  # noqa: E402
from lemo.application.skills.service import SkillsService  # noqa: E402
from lemo.domain.catalogue.models import SkillEntry  # noqa: E402


def _skill(**overrides: Any) -> dict[str, Any]:
    data = {
        "id": "skill-edge",
        "title": "Edge skill for agentic adoption",
        "purpose": "Cover edge discover paths",
        "situations": ["adopting agentic SDLC edge case"],
        "framework_refs": [{"path": "part-03-engineering-operating-model/07-agentic-sdlc.md"}],
        "evidence_only": True,
        "steps": ["review framework path"],
    }
    data.update(overrides)
    return data


def test_validate_missing_fields_and_evidence_flag() -> None:
    svc = SkillsService()
    ok, err = svc.validate(SkillEntry.from_dict(_skill(id="", title="")))
    assert ok is False
    assert err and "required" in err

    ok2, err2 = svc.validate(SkillEntry.from_dict(_skill(situations=[])))
    assert ok2 is False
    assert err2 and "situations" in err2

    ok3, err3 = svc.validate(SkillEntry.from_dict(_skill(evidence_only=False)))
    assert ok3 is False
    assert err3 and "evidence_only" in err3


def test_load_from_skills_file_and_get(tmp_path: Path) -> None:
    path = tmp_path / "skills.json"
    path.write_text(
        json.dumps(
            [
                _skill(),
                _skill(id="skill-bad", framework_refs=[], evidence_only=True),
            ]
        ),
        encoding="utf-8",
    )
    svc = SkillsService()
    loaded = svc.load_catalogue(path)
    assert {s.id for s in loaded} == {"skill-edge"}
    assert svc.get("nope") is None

    store_dir = tmp_path / "catalogue"
    store_dir.mkdir()
    (store_dir / "skills.json").write_text(json.dumps([_skill()]), encoding="utf-8")
    (store_dir / "concepts.json").write_text("[]", encoding="utf-8")
    (store_dir / "relationships.json").write_text("[]", encoding="utf-8")
    svc2 = SkillsService(store=CatalogueJsonStore(store_dir))
    assert svc2.get("skill-edge") is not None
    assert svc2.load_catalogue(store_dir)


class _Hit:
    path = "part-03-engineering-operating-model/07-agentic-sdlc.md"


class _Boom:
    def search(self, *a: Any, **k: Any) -> list[Any]:
        raise RuntimeError("down")


class _Hits:
    def search(self, *a: Any, **k: Any) -> list[Any]:
        return [_Hit()]


def test_discover_empty_catalogue(tmp_path: Path) -> None:
    store_dir = tmp_path / "catalogue"
    store_dir.mkdir()
    (store_dir / "skills.json").write_text("[]", encoding="utf-8")
    (store_dir / "concepts.json").write_text("[]", encoding="utf-8")
    (store_dir / "relationships.json").write_text("[]", encoding="utf-8")
    svc = SkillsService(store=CatalogueJsonStore(store_dir))
    assert svc.discover("anything at all") == []


def test_discover_retrieval_boost_and_exception(tmp_path: Path) -> None:
    store_dir = tmp_path / "catalogue"
    store_dir.mkdir()
    (store_dir / "skills.json").write_text(json.dumps([_skill()]), encoding="utf-8")
    (store_dir / "concepts.json").write_text("[]", encoding="utf-8")
    (store_dir / "relationships.json").write_text("[]", encoding="utf-8")

    boom = SkillsService(store=CatalogueJsonStore(store_dir), retrieval=_Boom())  # type: ignore[arg-type]
    found = boom.discover("adopting agentic SDLC")
    assert found and found[0].id == "skill-edge"

    boosted = SkillsService(
        store=CatalogueJsonStore(store_dir), retrieval=_Hits()  # type: ignore[arg-type]
    )
    found2 = boosted.discover("adopting agentic SDLC")
    assert found2 and found2[0].id == "skill-edge"

    # path mentioned in query also scores
    found3 = boosted.discover(
        "read part-03-engineering-operating-model/07-agentic-sdlc.md carefully"
    )
    assert found3

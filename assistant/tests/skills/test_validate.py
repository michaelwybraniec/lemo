"""Skills validate — reject empty/missing framework_refs."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from lemo.application.skills.service import SkillsService  # noqa: E402
from lemo.domain.catalogue.models import SkillEntry  # noqa: E402


def _base(**overrides) -> SkillEntry:
    data = {
        "id": "skill-test",
        "title": "Test skill",
        "purpose": "Validate schema",
        "situations": ["testing"],
        "framework_refs": [{"path": "overview/when-to-reach.md", "manifest_id": "when-to-reach"}],
        "evidence_only": True,
    }
    data.update(overrides)
    return SkillEntry.from_dict(data)


def test_validate_rejects_empty_framework_refs() -> None:
    svc = SkillsService()
    ok, err = svc.validate(_base(framework_refs=[]))
    assert ok is False
    assert err and "framework_refs" in err


def test_validate_rejects_ref_without_path_or_manifest() -> None:
    svc = SkillsService()
    ok, err = svc.validate(_base(framework_refs=[{"note": "no path"}]))
    assert ok is False
    assert err and "framework_ref" in err


def test_validate_accepts_curated_shape() -> None:
    svc = SkillsService()
    ok, err = svc.validate(_base())
    assert ok is True
    assert err is None


def test_load_catalogue_skips_invalid() -> None:
    svc = SkillsService()
    curated = svc.load_catalogue()
    assert curated
    for s in curated:
        assert s.framework_refs
        assert s.evidence_only is True


def test_validate_accepts_empty_required_tools() -> None:
    svc = SkillsService()
    ok, err = svc.validate(
        _base(
            required_tools=[],
            optional_tools=["search_framework"],
            forbidden_tools=[],
        )
    )
    assert ok is True
    assert err is None


def test_validate_rejects_unknown_tool() -> None:
    svc = SkillsService()
    ok, err = svc.validate(_base(optional_tools=["not_a_real_tool"]))
    assert ok is False
    assert err and "invalid_skill_tools" in err


def test_validate_rejects_required_forbidden_overlap() -> None:
    svc = SkillsService()
    ok, err = svc.validate(
        _base(required_tools=["search_framework"], forbidden_tools=["search_framework"])
    )
    assert ok is False
    assert err and "invalid_skill_tools" in err


def test_round_trip_contract_fields() -> None:
    entry = _base(
        implements_user_spec_slice="Slice",
        required_tools=[],
        optional_tools=["explain_topic"],
        success_outcome="Done",
        success_trajectory="A → B",
        recovery=[{"failure": "x", "fix": "y"}],
        steps=["one"],
    )
    again = SkillEntry.from_dict(entry.to_dict())
    assert again.implements_user_spec_slice == "Slice"
    assert again.optional_tools == ["explain_topic"]
    assert again.recovery == [{"failure": "x", "fix": "y"}]

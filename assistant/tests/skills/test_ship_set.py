"""012 ship-set validate_ship_set gate."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from lemo.application.skills.service import SkillsService  # noqa: E402
from lemo.domain.catalogue.models import SkillEntry  # noqa: E402


def _ship(**overrides) -> SkillEntry:
    data = {
        "id": "skill-test-ship",
        "title": "Ship skill",
        "purpose": "Full contract",
        "situations": ["ship test"],
        "framework_refs": [{"path": "overview/when-to-reach.md"}],
        "evidence_only": True,
        "implements_user_spec_slice": "Test PRIMARY slice",
        "required_tools": [],
        "optional_tools": ["search_framework"],
        "forbidden_tools": [],
        "success_outcome": "Checklist complete",
        "success_trajectory": "discover → steps → optional search",
        "recovery": [{"failure": "no refs", "fix": "abstain"}],
        "steps": ["Step one", "Step two"],
    }
    data.update(overrides)
    return SkillEntry.from_dict(data)


def test_validate_ship_set_accepts_full() -> None:
    ok, err = SkillsService().validate_ship_set(_ship())
    assert ok is True
    assert err is None


def test_validate_ship_set_rejects_empty_steps() -> None:
    ok, err = SkillsService().validate_ship_set(_ship(steps=[]))
    assert ok is False
    assert err and "steps" in err


def test_validate_ship_set_rejects_missing_slice() -> None:
    ok, err = SkillsService().validate_ship_set(_ship(implements_user_spec_slice=""))
    assert ok is False
    assert err and "implements_user_spec_slice" in err


def test_domain_ship_set_catalogue_passes() -> None:
    from lemo.application.skills.ship_set import DOMAIN_SHIP_SET_IDS
    from lemo.application.skills.tool_allowlist import ALLOWED_TOOL_IDS

    svc = SkillsService()
    by_id = {s.id: s for s in svc.list()}
    assert set(DOMAIN_SHIP_SET_IDS) <= set(by_id)
    for sid in DOMAIN_SHIP_SET_IDS:
        entry = by_id[sid]
        ok, err = svc.validate_ship_set(entry)
        assert ok, f"{sid}: {err}"
        assert entry.required_tools == []
        for name in entry.optional_tools + entry.forbidden_tools:
            assert name in ALLOWED_TOOL_IDS
        assert entry.framework_refs

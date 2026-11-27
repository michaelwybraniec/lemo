"""Capability matrix — refuse disabled/unknown; list enabled only."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from lemo.adapters.capabilities_json.store import CapabilitiesJsonStore  # noqa: E402
from lemo.application.capabilities.service import CapabilityService  # noqa: E402


def test_list_enabled_subset_of_matrix() -> None:
    svc = CapabilityService()
    all_ids = {c.id for c in svc.all()}
    enabled = svc.list_enabled()
    assert enabled
    assert all(c.enabled for c in enabled)
    assert {c.id for c in enabled} <= all_ids
    assert "gap_analysis" in {c.id for c in enabled}
    assert "maturity_assessment" not in {c.id for c in enabled}


def test_refuse_disabled_capability() -> None:
    svc = CapabilityService()
    out = svc.refuse("maturity_assessment")
    assert out is not None
    assert out["code"] == "unsupported_capability"
    assert "criteria" in out["message"].lower() or "disabled" in out["message"].lower()


def test_refuse_unknown_capability() -> None:
    svc = CapabilityService()
    out = svc.refuse("not_a_real_capability")
    assert out is not None
    assert out["code"] == "unsupported_capability"


def test_refuse_none_when_enabled() -> None:
    svc = CapabilityService()
    assert svc.refuse("gap_analysis") is None
    assert svc.type_allowed("gap_analysis") is True
    assert svc.type_allowed("assessment") is False


def test_tmp_matrix_store(tmp_path: Path) -> None:
    path = tmp_path / "matrix.json"
    path.write_text(
        json.dumps(
            {
                "capabilities": [
                    {
                        "id": "only_off",
                        "title": "Off",
                        "enabled": False,
                        "refuse_reason": "off",
                        "evidence_refs": [],
                        "deliverable_types": [],
                    }
                ]
            }
        ),
        encoding="utf-8",
    )
    svc = CapabilityService(store=CapabilitiesJsonStore(path))
    assert svc.list_enabled() == []
    assert svc.refuse("only_off")["code"] == "unsupported_capability"

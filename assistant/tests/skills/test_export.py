"""012 dual packaging — SKILL.md export + drift."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from lemo.application.skills.export import check_drift, export_ship_set  # noqa: E402
from lemo.application.skills.ship_set import DOMAIN_SHIP_SET_IDS  # noqa: E402


def test_export_ship_set_writes_skill_md(tmp_path: Path) -> None:
    root = tmp_path / "skills"
    paths = export_ship_set(root=root)
    assert len(paths) == len(DOMAIN_SHIP_SET_IDS)
    for sid in DOMAIN_SHIP_SET_IDS:
        skill = root / sid / "SKILL.md"
        assert skill.is_file()
        text = skill.read_text(encoding="utf-8")
        assert sid in text or "Purpose" in text
        policy = root / sid / "reference" / "tool-policy.md"
        assert policy.is_file()
        assert "required" in policy.read_text(encoding="utf-8").lower()
        modes = root / sid / "reference" / "run-modes.md"
        body = modes.read_text(encoding="utf-8").lower()
        assert "mcp" in body and "no-tools" in body and "symbiosis" in body


def test_check_drift_fails_on_purpose_mismatch(tmp_path: Path) -> None:
    root = tmp_path / "skills"
    export_ship_set(root=root)
    sid = DOMAIN_SHIP_SET_IDS[0]
    path = root / sid / "SKILL.md"
    path.write_text("# broken\nPurpose: NOT THE REAL PURPOSE\n", encoding="utf-8")
    report = check_drift(root=root)
    assert report.ok is False
    assert report.code == "export_drift"
    assert sid in report.mismatched


def test_check_drift_ok_after_export(tmp_path: Path) -> None:
    root = tmp_path / "skills"
    export_ship_set(root=root)
    report = check_drift(root=root)
    assert report.ok is True

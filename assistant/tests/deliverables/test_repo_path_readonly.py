"""008 US2 — generate must not write into repo_path."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from lemo.adapters.outputs_fs.store import OutputsFsStore  # noqa: E402
from lemo.application.capabilities.service import CapabilityService  # noqa: E402
from lemo.application.deliverables.service import DeliverableService  # noqa: E402

FIXTURE = ROOT / "tests" / "fixtures" / "mini_repo"


def test_fixture_unchanged_after_generate(tmp_path: Path) -> None:
    before = {p.name: p.read_bytes() for p in FIXTURE.iterdir() if p.is_file()}
    DeliverableService(
        capabilities=CapabilityService(),
        outputs=OutputsFsStore(tmp_path / "outputs"),
    ).generate(
        type="gap_analysis",
        situation="readiness",
        options={"repo_path": str(FIXTURE), "write": True, "framework_version": "t"},
    )
    after = {p.name: p.read_bytes() for p in FIXTURE.iterdir() if p.is_file()}
    assert before == after
    assert set(before) == set(after)

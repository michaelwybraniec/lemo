"""008 US3 — curated codebase current-state skill."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from lemo.application.skills.service import SkillsService  # noqa: E402


def test_codebase_skill_discovers() -> None:
    svc = SkillsService()
    ranked = svc.discover(
        "assess local product codebase for market readiness",
        top_k=5,
    )
    ids = [s.id for s in ranked]
    assert "skill-codebase-current-state" in ids
    skill = next(s for s in ranked if s.id == "skill-codebase-current-state")
    assert skill.framework_refs
    assert skill.evidence_only is True

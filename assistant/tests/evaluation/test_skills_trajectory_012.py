"""012 trajectory eval fixtures."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from lemo.application.skills.trajectory import evaluate_trajectory  # noqa: E402

FIX = Path(__file__).parent / "fixtures" / "skills_trajectory"


def _load(name: str) -> dict:
    return json.loads((FIX / name).read_text(encoding="utf-8"))


def test_trajectory_codebase_positive() -> None:
    ok, detail = evaluate_trajectory(_load("codebase_current_state.json"))
    assert ok, detail


def test_trajectory_mcp_builder_positive() -> None:
    ok, detail = evaluate_trajectory(_load("mcp_builder_lemo.json"))
    assert ok, detail


def test_trajectory_fabricate_negative() -> None:
    ok, detail = evaluate_trajectory(_load("fabricate_negative.json"))
    assert ok, detail

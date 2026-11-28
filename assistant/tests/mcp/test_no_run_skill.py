"""012 foundation — MCP registry must not expose run_skill / invoke_skill."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from lemo.adapters.mcp_stdio.catalogue import registry_names  # noqa: E402
from lemo.application.health import IMPLEMENTED_TOOLS  # noqa: E402
from lemo.application.skills.tool_allowlist import FORBIDDEN_RUNNER_NAMES  # noqa: E402


def test_registry_excludes_skill_runners() -> None:
    live = registry_names()
    for name in FORBIDDEN_RUNNER_NAMES:
        assert name not in live
        assert name not in IMPLEMENTED_TOOLS


def test_skills_discover_present_not_run_skill() -> None:
    live = registry_names()
    assert "skills_discover" in live
    assert "run_skill" not in live
    assert "invoke_skill" not in live

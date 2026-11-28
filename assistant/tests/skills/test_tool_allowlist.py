"""012 foundation — tool allowlist accept/reject."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from lemo.application.health import IMPLEMENTED_TOOLS  # noqa: E402
from lemo.application.skills.tool_allowlist import (  # noqa: E402
    ALLOWED_TOOL_IDS,
    FORBIDDEN_RUNNER_NAMES,
    assert_tools_allowed,
    is_allowed,
)


def test_allowlist_matches_implemented_tools() -> None:
    assert ALLOWED_TOOL_IDS == frozenset(IMPLEMENTED_TOOLS)
    assert "skills_discover" in ALLOWED_TOOL_IDS
    assert "generate_deliverable" in ALLOWED_TOOL_IDS


def test_assert_tools_allowed_accepts_known() -> None:
    assert_tools_allowed(["health", "search_framework", "explain_topic"])
    assert_tools_allowed([])


def test_assert_tools_allowed_rejects_unknown() -> None:
    with pytest.raises(ValueError, match="invalid_skill_tools"):
        assert_tools_allowed(["search_framework", "not_a_real_tool"])


def test_runner_names_not_on_allowlist() -> None:
    for name in FORBIDDEN_RUNNER_NAMES:
        assert name not in ALLOWED_TOOL_IDS
        assert is_allowed(name) is False

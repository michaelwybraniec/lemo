"""MCP / capability tool names allowed on SkillEntry tool-policy fields.

Must stay aligned with ``IMPLEMENTED_TOOLS`` / MCP ``TOOL_REGISTRY`` (contract 012).
Unknown names → ``invalid_skill_tools`` at validate time (US2).
"""

from __future__ import annotations

from lemo.application.health import IMPLEMENTED_TOOLS

ALLOWED_TOOL_IDS: frozenset[str] = frozenset(IMPLEMENTED_TOOLS)

FORBIDDEN_RUNNER_NAMES: frozenset[str] = frozenset({"run_skill", "invoke_skill"})


def assert_tools_allowed(names: list[str] | tuple[str, ...] | set[str]) -> None:
    """Raise ``ValueError`` with ``invalid_skill_tools`` if any name is not allowlisted."""
    unknown = sorted({n for n in names if n not in ALLOWED_TOOL_IDS})
    if unknown:
        raise ValueError(f"invalid_skill_tools: unknown tool names {unknown}")


def is_allowed(name: str) -> bool:
    return name in ALLOWED_TOOL_IDS

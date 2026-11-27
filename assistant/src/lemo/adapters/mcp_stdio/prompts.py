"""MCP prompts — situation_to_scope must not invent framework content."""

from __future__ import annotations

SITUATION_TO_SCOPE = """You help map a user's engineering situation to One Front Framework scope.

Rules:
- Propose candidate framework domains/practices only when evidence can come from the framework corpus via tools.
- Prefer calling search_framework / explain_topic over guessing.
- Never invent practices, artifacts, or claims that are not supported by retrieved framework evidence.
- If coverage is weak or outside the framework, say so and prefer abstain / ask to narrow — do not fabricate content.
- Ask for one soft confirm (narrow / broaden / accept) rather than interrogating.

User situation:
{{situation}}
"""


def situation_to_scope_prompt(situation: str) -> str:
    return SITUATION_TO_SCOPE.replace("{{situation}}", situation.strip())


def prompt_names() -> tuple[str, ...]:
    return ("situation_to_scope",)

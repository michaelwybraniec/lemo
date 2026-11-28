"""MCP prompts — must not invent framework content."""

from __future__ import annotations

SITUATION_TO_SCOPE = """You help map a user's engineering situation to One Front Framework scope.

Rules:
- Propose candidate framework domains/practices only when evidence can come from the framework corpus via tools.
- Prefer calling search_framework / explain_topic / catalogue_browse / skills_discover / capability_list over guessing.
- For GapAnalysis: call generate_deliverable(type="gap_analysis", …); refuse inventing other deliverable types.
- Never invent practices, artifacts, or claims that are not supported by retrieved framework evidence.
- If coverage is weak or outside the framework, say so and prefer abstain / ask to narrow — do not fabricate content.
- Ask for one soft confirm (narrow / broaden / accept) rather than interrogating.

User situation:
{{situation}}
"""

DISCOVER_SKILLS_FOR_SITUATION = """You help discover curated Lemo skills for a situation.

Rules:
- Call skills_discover with the user situation; only curated skills with framework_refs may be recommended.
- Never invent new skills or claim a skill exists if discover did not return it.
- Follow the returned skill's numbered steps; call listed optional_tools only when available.
- Empty required_tools means the skill is valid offline as a checklist (no tools required).
- Prefer skills_discover then search_framework / explain_topic for supporting evidence.
- If no curated skill matches, say so honestly — do not fabricate.
- Do not call run_skill or invent MCP tools.

User situation:
{{situation}}
"""


def situation_to_scope_prompt(situation: str) -> str:
    return SITUATION_TO_SCOPE.replace("{{situation}}", situation.strip())


def discover_skills_for_situation_prompt(situation: str) -> str:
    return DISCOVER_SKILLS_FOR_SITUATION.replace("{{situation}}", situation.strip())


def prompt_names() -> tuple[str, ...]:
    return ("situation_to_scope", "discover_skills_for_situation")

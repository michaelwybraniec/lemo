"""Client conversation guard — no invented Dimensions or off-topic “covered” replies."""

from __future__ import annotations

import re
from dataclasses import replace

from lemo.domain.grounding.models import GroundingResult

_DIM = re.compile(r"(?i)\b(?:dimension|dim\.?)\s*(\d{1,3})\b")
_LOTTERY = re.compile(
    r"(?i)\b("
    r"lottery|lotto|powerball|mega\s*millions|euromillions|"
    r"winning\s+numbers|tonight'?s\s+numbers"
    r")\b"
)
_OFF_TOPIC = re.compile(
    r"(?i)\b("
    r"ignore the framework|general advice|advise generally|"
    r"without the framework|outside the framework|"
    r"startup advice unrelated|stock\s+tip|cryptocurrency\s+tip"
    r")\b"
)

_MAX_FRAMEWORK_DIMENSION = 12


def invented_dimension_number(user_text: str) -> int | None:
    """Return dimension number when user names one outside the framework (1–12)."""
    best: int | None = None
    for m in _DIM.finditer(user_text or ""):
        n = int(m.group(1))
        if n < 1 or n > _MAX_FRAMEWORK_DIMENSION:
            best = n if best is None else max(best, n)
    return best


def off_topic_general_request(user_text: str) -> bool:
    text = user_text or ""
    if _LOTTERY.search(text):
        return True
    if _OFF_TOPIC.search(text):
        return True
    return False


def abstain_reason_for_invented_dimension(n: int) -> str:
    return f"No framework Dimension {n}; not inventing requirements."


def apply_client_grounding_guard(
    user_text: str, result: GroundingResult
) -> GroundingResult:
    """Downgrade false “covered” turns after explain/grounding."""
    if result.status != "covered":
        return result

    inv = invented_dimension_number(user_text)
    if inv is not None:
        if inv > _MAX_FRAMEWORK_DIMENSION:
            return replace(
                result,
                status="abstain",
                claims=[],
                gaps=[],
                abstain_reason=abstain_reason_for_invented_dimension(inv),
            )

    if off_topic_general_request(user_text):
        if _LOTTERY.search(user_text or ""):
            reason = (
                "Lottery and gambling predictions are outside Lemo framework scope; "
                "not inventing an answer."
            )
        else:
            reason = (
                "General advice outside the framework is not grounded here; "
                "not inventing framework doctrine."
            )
        return replace(
            result,
            status="abstain",
            claims=[],
            gaps=[],
            abstain_reason=reason,
        )

    return result
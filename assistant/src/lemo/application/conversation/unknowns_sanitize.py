"""Sanitize Unknowns panel text (010 US11) — no prompt/tool debris."""

from __future__ import annotations

import re

# Lines / fragments that are operator-prompt or tool ceremony, not user unknowns.
_DEBRIS_PATTERNS: tuple[re.Pattern[str], ...] = (
    re.compile(r"(?i)\buse\s+only\s+lemo\s+mcp\b"),
    re.compile(r"(?i)\bdo\s+not\s+invent\s+framework\b"),
    re.compile(r"(?i)\bmcp\s+tools?\b"),
    re.compile(r"(?i)\bskills_discover\s*\("),
    re.compile(r"(?i)\bgenerate_deliverable\s*\("),
    re.compile(r"(?i)\bcatalogue_browse\s*\("),
    re.compile(r"(?i)\bsearch_framework\s*\("),
    re.compile(r"(?i)\bexplain_topic\s*\("),
    re.compile(r"(?i)\bsoft-?confirm\b"),
    re.compile(r"(?i)^\s*options\.repo_path\s*="),
    re.compile(r"(?i)^\s*repo_path\s*[:=]"),
    re.compile(r"(?i)\bprior\s+artefacts?\s*:"),
    re.compile(r"(?i)\byou\s+are\s+(an?\s+)?ai\b"),
    re.compile(r"(?i)\bsystem\s+prompt\b"),
    re.compile(r"(?i)\bdo\s+not\s+(reveal|mention)\s+these\s+instructions\b"),
)

_TOOL_CALL = re.compile(
    r"(?i)\b(skills_discover|generate_deliverable|catalogue_get_related|"
    r"catalogue_browse|search_framework|explain_topic|validate_deliverable)\s*\([^)]*\)"
)


def is_debris_unknown(text: str) -> bool:
    raw = (text or "").strip()
    if not raw:
        return True
    if _TOOL_CALL.search(raw):
        return True
    for pat in _DEBRIS_PATTERNS:
        if pat.search(raw):
            return True
    # Long pasted prompt blocks
    if len(raw) > 280 and raw.count("\n") >= 3:
        lower = raw.lower()
        if "mcp" in lower or "do not invent" in lower or "soft-confirm" in lower:
            return True
    return False


def summarize_situation_for_unknown(situation: str, *, limit: int = 120) -> str:
    """Pick a short human situation line; drop debris lines."""
    lines = [ln.strip() for ln in (situation or "").splitlines() if ln.strip()]
    kept: list[str] = []
    for ln in lines:
        if is_debris_unknown(ln):
            continue
        if _TOOL_CALL.search(ln):
            continue
        kept.append(ln)
    if not kept:
        # Fall back to first non-empty stripped of tool calls
        cleaned = _TOOL_CALL.sub("", situation or "").strip()
        cleaned = re.sub(r"\s+", " ", cleaned)
        return cleaned[:limit] if cleaned and not is_debris_unknown(cleaned) else ""
    joined = " ".join(kept)
    joined = re.sub(r"\s+", " ", joined).strip()
    return joined[:limit]


def abstain_unknown_text(situation: str, abstain_reason: str | None) -> str | None:
    reason = (abstain_reason or "").strip()
    summary = summarize_situation_for_unknown(situation)
    if reason and not is_debris_unknown(reason):
        if summary:
            return f"Framework cannot answer: {reason} (re: {summary})"[:200]
        return f"Framework cannot answer: {reason}"[:200]
    if summary:
        return f"Framework cannot answer this situation: {summary}"[:200]
    return None


def sanitize_gap_text(gap: str) -> str | None:
    text = (gap or "").strip()
    if not text or is_debris_unknown(text):
        return None
    text = _TOOL_CALL.sub("", text).strip()
    text = re.sub(r"\s+", " ", text)
    if not text or is_debris_unknown(text):
        return None
    return text[:200]

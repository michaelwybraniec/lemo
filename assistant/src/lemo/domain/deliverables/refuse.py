"""Structured refuse codes for deliverable generation (008)."""

from __future__ import annotations

from typing import Any

REMOTE_REPO_URL_WITHOUT_PATH = "remote_repo_url_without_path"
REPO_PATH_MISSING = "repo_path_missing"
REPO_PATH_FORBIDDEN = "repo_path_forbidden"

REFUSE_CODES = frozenset(
    {
        REMOTE_REPO_URL_WITHOUT_PATH,
        REPO_PATH_MISSING,
        REPO_PATH_FORBIDDEN,
    }
)

_REMOTE_NEXT_STEP = (
    "Clone or open a local checkout and pass options.repo_path (absolute directory). "
    "Remote GitHub/GitLab URLs are not fetched in v1."
)


def refuse_payload(
    *,
    code: str,
    type: str = "gap_analysis",
    message: str | None = None,
    detected_url: str | None = None,
) -> dict[str, Any]:
    """Build a structured refuse dict (no deliverable / no INDEX append)."""
    if code == REMOTE_REPO_URL_WITHOUT_PATH and message is None:
        message = _REMOTE_NEXT_STEP
    elif message is None:
        message = f"Deliverable refused: {code}"
    out: dict[str, Any] = {
        "code": code,
        "type": type,
        "message": message,
    }
    if detected_url:
        out["detected_url"] = detected_url
    return out

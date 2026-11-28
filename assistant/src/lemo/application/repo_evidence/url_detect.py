"""Detect remote git-host URLs in situation / options (008 research R6)."""

from __future__ import annotations

import re
from typing import Any

_HOSTS = (
    r"github\.com",
    r"gitlab\.com",
    r"bitbucket\.org",
    r"raw\.githubusercontent\.com",
)

_HTTPS = re.compile(
    rf"(?i)\bhttps?://(?:www\.)?(?:{'|'.join(_HOSTS)})/[^\s\]\)\"']+",
)
_SSH = re.compile(
    r"(?i)\bgit@(?:github\.com|gitlab\.com|bitbucket\.org):[^\s\]\)\"']+",
)


def detect_remote_repo_url(
    situation: str,
    options: dict[str, Any] | None = None,
) -> str | None:
    """Return first remote repo locator found, or None."""
    options = options or {}
    candidates: list[str] = []
    for key in ("repo_url", "url", "repository"):
        val = options.get(key)
        if isinstance(val, str) and val.strip():
            candidates.append(val.strip())
    if situation:
        candidates.append(situation)

    for text in candidates:
        m = _HTTPS.search(text)
        if m:
            return m.group(0).rstrip(".,;")
        m = _SSH.search(text)
        if m:
            return m.group(0).rstrip(".,;")
    return None


def has_usable_repo_path(options: dict[str, Any] | None) -> bool:
    """True when options.repo_path is a non-empty string (existence checked later)."""
    if not options:
        return False
    path = options.get("repo_path")
    return isinstance(path, str) and bool(path.strip())

"""008 US1 — remote URL detection."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from lemo.application.repo_evidence.url_detect import (  # noqa: E402
    detect_remote_repo_url,
    has_usable_repo_path,
)


def test_detect_https_github_in_situation() -> None:
    url = detect_remote_repo_url(
        "Assess https://github.com/michaelwybraniec/one-front-nuxt for markets"
    )
    assert url == "https://github.com/michaelwybraniec/one-front-nuxt"


def test_detect_ssh_and_options_repo_url() -> None:
    assert detect_remote_repo_url("x", {"repo_url": "git@gitlab.com:org/repo.git"}) == (
        "git@gitlab.com:org/repo.git"
    )


def test_no_url() -> None:
    assert detect_remote_repo_url("Phase 1 current state for our org") is None


def test_usable_repo_path() -> None:
    assert has_usable_repo_path({"repo_path": "/tmp/checkout"}) is True
    assert has_usable_repo_path({}) is False
    assert has_usable_repo_path({"repo_path": "  "}) is False

"""SC-039 automated subset — static a11y / brand tokens on Client public shell."""

from __future__ import annotations

from pathlib import Path

import pytest

CLIENT_PUBLIC = Path(__file__).resolve().parents[2] / "client" / "public"
INDEX = CLIENT_PUBLIC / "index.html"
TOKENS = CLIENT_PUBLIC / "tokens.css"


def test_sc039_skip_link_and_landmarks() -> None:
    html = INDEX.read_text(encoding="utf-8")
    assert "lemo-skip-link" in html
    assert 'href="#situation"' in html or 'href="#pane-centre"' in html
    assert 'role="banner"' in html
    assert 'id="pane-centre"' in html and 'role="main"' in html
    assert 'id="pane-left"' in html
    assert 'id="pane-right"' in html
    assert 'aria-label="Helpful"' in html
    assert "👍" not in html


def test_sc039_scope_and_confidential_labels() -> None:
    html = INDEX.read_text(encoding="utf-8")
    assert 'data-scope-action="accept"' in html and "aria-label" in html
    assert 'aria-label="Accept proposed scope"' in html
    assert 'aria-label="Confidential mode"' in html or (
        'aria-label="Mark outputs confidential"' in html
    )


def test_sc039_white_background_and_border_tokens() -> None:
    css = TOKENS.read_text(encoding="utf-8")
    assert "--color-bg: #ffffff" in css or "--color-bg:#ffffff" in css.replace(" ", "")
    assert "--color-border" in css
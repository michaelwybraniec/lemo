"""011 US5 — motion + reduced-motion static asserts."""

from __future__ import annotations

from pathlib import Path

CLIENT_PUBLIC = Path(__file__).resolve().parents[2] / "client" / "public"
DOCS = Path(__file__).resolve().parents[2] / "docs"


def test_motion_and_reduced_motion_css() -> None:
    tokens = (CLIENT_PUBLIC / "tokens.css").read_text(encoding="utf-8")
    assert "lemo-workspace-reveal" in tokens
    assert "lemo-scope-appear" in tokens or "lemo-motion-scope" in tokens
    assert "prefers-reduced-motion" in tokens
    assert "lemo-motion-artefact" in tokens or "lemo-artefact-open" in tokens


def test_a11y_doc_keyboard_path() -> None:
    doc = (DOCS / "a11y-client.md").read_text(encoding="utf-8")
    assert "Accept" in doc or "scope" in doc.lower()
    assert "Generate" in doc or "artefact" in doc.lower()
    assert "keyboard" in doc.lower()
    assert "Recorded walkthrough" in doc or "SC-006" in doc


def test_keyboard_path_controls_exist() -> None:
    html = (CLIENT_PUBLIC / "index.html").read_text(encoding="utf-8")
    for marker in (
        'id="situation"',
        'id="send"',
        'data-scope-action="accept"',
        'id="deliverable-generate"',
        'id="artefact-body"',
        'id="journey-advance"',
    ):
        assert marker in html, marker
    js = (CLIENT_PUBLIC / "js" / "main.js").read_text(encoding="utf-8")
    assert "setJourneyAdvanceEnabled" in js
    assert 'data-scope-action="accept"' in js or "scope-action" in js

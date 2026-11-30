"""SC-016 — Client shell must expose full workspace composition (not chat-only)."""

from __future__ import annotations

from pathlib import Path

import pytest

CLIENT_PUBLIC = Path(__file__).resolve().parents[2] / "client" / "public"
INDEX = CLIENT_PUBLIC / "index.html"


def _html() -> str:
    assert INDEX.is_file(), f"missing {INDEX}"
    return INDEX.read_text(encoding="utf-8")


@pytest.mark.parametrize(
    "marker,description",
    [
        ("id=\"situation\"", "situation input"),
        ("id=\"memory-strip\"", "memory strip"),
        ("id=\"messages\"", "conversation messages"),
        ("id=\"orientation-map\"", "orientation map"),
        ("id=\"unknowns-list\"", "unknowns panel"),
        ("id=\"artefact-body\"", "artefact centre"),
        ("id=\"trust-strip\"", "trust / disclosure strip"),
        ("id=\"settings-drawer\"", "settings"),
        ("id=\"scope-section\"", "scope section"),
        ("id=\"deliverable-generate\"", "generate deliverable"),
    ],
)
def test_sc016_surface_markers(marker: str, description: str) -> None:
    html = _html()
    assert marker in html, f"SC-016 missing {description} ({marker})"


def test_sc016_not_chat_only_shell() -> None:
    html = _html()
    required = (
        "memory-strip",
        "orientation-map",
        "artefact-body",
        "trust-strip",
        "settings-drawer",
    )
    missing = [m for m in required if m not in html]
    assert not missing, f"chat-only risk; missing: {missing}"


def test_sc016_first_paint_progressive_disclosure() -> None:
    html = _html()
    assert "lemo-first-paint" in html
    assert 'id="open-workspace"' in html
    assert "lemo-hero-compose" in html
    tokens = (CLIENT_PUBLIC / "tokens.css").read_text(encoding="utf-8")
    assert "body.lemo-first-paint:not(.lemo-workspace-open)" in tokens
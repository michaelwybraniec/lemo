"""SC-041 design-system automated subset."""

from __future__ import annotations

from pathlib import Path

CLIENT_PUBLIC = Path(__file__).resolve().parents[2] / "client" / "public"
INDEX = CLIENT_PUBLIC / "index.html"
TOKENS = CLIENT_PUBLIC / "tokens.css"
CONTRACT = (
    Path(__file__).resolve().parents[2]
    / "specs"
    / "010-lemo-client-surface"
    / "contracts"
    / "design-system.md"
)


def test_sc041_tokens_and_forbidden_faces() -> None:
    css = TOKENS.read_text(encoding="utf-8")
    html = INDEX.read_text(encoding="utf-8")
    assert "--color-bg: #ffffff" in css or "--color-bg:#ffffff" in css.replace(" ", "")
    assert "--radius-sm: 6px" in css or "--radius-sm:6px" in css.replace(" ", "")
    assert "--radius-md: 8px" in css or "--radius-md:8px" in css.replace(" ", "")
    assert "Geist Sans" in css or "geist" in html.lower()
    # Forbidden brand faces must not be primary font-family
    primary = ""
    for line in css.splitlines():
        if "--font-sans" in line:
            primary = line.lower()
            break
    assert "inter" not in primary
    assert "roboto" not in primary
    assert "arial" not in primary
    assert 'rel="icon"' in html and "lemo-icon" in html
    assert "lemo.png" in html
    assert CONTRACT.is_file()


def test_sc041_no_purple_glass_default() -> None:
    css = TOKENS.read_text(encoding="utf-8")
    assert "purple" not in css.lower()
    assert "backdrop-filter" not in css.lower()
    assert "box-shadow: 0 10px" not in css

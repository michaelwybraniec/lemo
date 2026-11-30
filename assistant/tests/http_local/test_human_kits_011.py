"""011 US6 — human review kits exist (engineering only; SC still open)."""

from __future__ import annotations

from pathlib import Path

DOCS = Path(__file__).resolve().parents[2] / "docs"


def test_human_kit_files_exist() -> None:
    brand = DOCS / "brand-sc007-review.md"
    usability = DOCS / "usability-sc003-sc009-kit.md"
    assert brand.is_file()
    assert usability.is_file()
    brand_text = brand.read_text(encoding="utf-8")
    assert "Reviewer" in brand_text or "reviewer" in brand_text.lower()
    usability_text = usability.read_text(encoding="utf-8")
    assert "SC-003" in usability_text or "SC-009" in usability_text

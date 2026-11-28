"""012 docs — SC-001 phrases + ADR-0008 presence."""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DOCS = ROOT / "docs"


def test_sc001_phrases_in_skills_catalogue() -> None:
    text = (DOCS / "skills-catalogue.md").read_text(encoding="utf-8").lower()
    assert "spec → skill → tools" in text or "spec→skill→tools" in text.replace(" ", "")
    assert "no-tools" in text or "no tools" in text
    assert "symbiosis" in text
    assert "mcp" in text
    assert "not** mcp primitives" in text or "not mcp primitives" in text.replace("*", "")
    assert "run_skill" in text
    assert "offline" in text or "no-tools" in text
    # three modes section
    assert "three run modes" in text


def test_adr_0008_accepted() -> None:
    adr = (DOCS / "adr" / "ADR-0008-skills-portable-contract.md").read_text(encoding="utf-8")
    assert "**Status:** Accepted" in adr
    assert "run_skill" in adr
    assert "symbiosis" in adr
    assert "assistant/" in adr


def test_mcp_catalogue_cross_link() -> None:
    md = (DOCS / "mcp-capability-catalogue.md").read_text(encoding="utf-8").lower()
    assert "symbiosis" in md or "no-tools" in md or "run_skill" in md
    assert "skills-catalogue" in md


def test_handoff_011_skill_invoke() -> None:
    path = DOCS / "handoff-011-skill-invoke.md"
    assert path.is_file()
    text = path.read_text(encoding="utf-8").lower()
    assert "unknown skill" in text or "unknown" in text
    assert "required" in text
    assert "empty" in text
    assert "abstain" in text
    assert "refuse" in text

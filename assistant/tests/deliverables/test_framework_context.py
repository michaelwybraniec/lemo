"""009 US2: covered vs framework_context split."""

from pathlib import Path

from lemo.application.deliverables.service import DeliverableService, excerpt_for_context

FIX = Path(__file__).resolve().parents[1] / "fixtures" / "mini_repo"


def test_excerpt_strips_mermaid_fences():
    raw = (
        "# Framework map\n\n```mermaid\nflowchart LR\n  D1 --> D2\n```\n\n"
        "Related Dimensions under each Phase."
    )
    out = excerpt_for_context(raw, limit=240)
    assert "```" not in out
    assert "flowchart" not in out
    assert "Related Dimensions" in out


def test_excerpt_strips_template_placeholders():
    raw = (
        "# Current-state assessment — {{org / product area}}\n\n"
        "**Owner:** {{name}}  \n**Date:** {{YYYY-MM-DD}}  \n"
        "**Phase:** 1 — Understand the current state"
    )
    out = excerpt_for_context(raw, limit=240)
    assert "{{" not in out
    assert "}}" not in out
    assert "Understand the current state" in out


def test_framework_context_not_in_covered():
    svc = DeliverableService()
    out = svc.generate(
        type="gap_analysis",
        situation="Phase 1 understand current state",
        options={"repo_path": str(FIX), "write": False},
    )
    assert "deliverable" in out, out
    body = out["deliverable"]["body"]
    assert "framework_context" in body
    for item in body["framework_context"]:
        desc = item.get("description") or ""
        assert "```" not in desc
        assert "flowchart" not in desc.lower()
    for c in body["covered"]:
        assert "Level | Example evidence" not in (c.get("description") or "")
        assert not (c.get("description") or "").startswith("### ")


def test_markdown_distinct_sections():
    svc = DeliverableService()
    out = svc.generate(
        type="gap_analysis",
        situation="Phase 1 understand current state",
        options={"repo_path": str(FIX), "write": True},
    )
    paths = out.get("paths") or {}
    md_path = paths.get("markdown") or paths.get("md")
    assert md_path, paths
    md = Path(md_path).read_text(encoding="utf-8")
    assert "## Covered (repo)" in md
    assert "## Framework context" in md


def test_covered_may_include_local_evidence_paths():
    svc = DeliverableService()
    out = svc.generate(
        type="gap_analysis",
        situation="Phase 1 understand current state",
        options={"repo_path": str(FIX), "write": False},
    )
    covered = out["deliverable"]["body"]["covered"]
    assert covered
    assert any(c.get("local_evidence_paths") for c in covered)

"""009 US2: covered vs framework_context split."""

from pathlib import Path

from lemo.application.deliverables.service import DeliverableService

FIX = Path(__file__).resolve().parents[1] / "fixtures" / "mini_repo"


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

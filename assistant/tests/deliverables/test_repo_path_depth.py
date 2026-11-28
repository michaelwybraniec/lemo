"""009 US3: generate sees nested allowlisted evidence."""

from pathlib import Path

from lemo.application.deliverables.service import DeliverableService

NEST = Path(__file__).resolve().parents[1] / "fixtures" / "mono_nested"


def test_generate_includes_nested_compose():
    before = {p.relative_to(NEST) for p in NEST.rglob("*") if p.is_file()}
    svc = DeliverableService()
    out = svc.generate(
        type="gap_analysis",
        situation="Phase 1 current state packaging evidence",
        options={"repo_path": str(NEST), "write": False},
    )
    assert "deliverable" in out, out
    paths = [e["path"] for e in out["deliverable"]["body"]["local_evidence"]]
    assert any("compose" in p.lower() for p in paths), paths
    after = {p.relative_to(NEST) for p in NEST.rglob("*") if p.is_file()}
    assert before == after

from pathlib import Path

from lemo.application.deliverables.service import DeliverableService

LOC = Path(__file__).resolve().parents[1] / "fixtures" / "local_only_tool"
MINI = Path(__file__).resolve().parents[1] / "fixtures" / "mini_repo"


def test_local_only_fixture_out_of_scope():
    svc = DeliverableService()
    out = svc.generate(
        type="gap_analysis",
        situation="Dimension 12 and Phase 5 operational readiness",
        options={"repo_path": str(LOC), "write": False},
    )
    apps = out["deliverable"]["body"].get("applicability") or []
    assert any(
        a.get("status") == "out_of_scope"
        and ("12" in str(a.get("scope")) or "5" in str(a.get("scope")))
        for a in apps
    ), apps
    for g in out["deliverable"]["body"]["gaps"]:
        refs = " ".join(g.get("framework_refs") or [])
        desc = (g.get("description") or "").lower()
        assert not (
            ("docker" in desc or "compose" in desc)
            and ("12-technical" in refs or "dimensions/12" in refs)
        ), g


def test_mini_repo_not_blanket_dim12_na():
    svc = DeliverableService()
    out = svc.generate(
        type="gap_analysis",
        situation="Dimension 12 for our production kubernetes with on-call",
        options={"repo_path": str(MINI), "write": False},
    )
    apps = out["deliverable"]["body"].get("applicability") or []
    assert not any(
        a.get("status") == "out_of_scope" and "dimension:12" in str(a.get("scope"))
        for a in apps
    ), apps

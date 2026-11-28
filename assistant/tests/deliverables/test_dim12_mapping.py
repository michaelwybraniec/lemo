"""009 US1: DeliverableService must not pair packaging absence with Dim 12."""

from pathlib import Path

from lemo.application.deliverables.service import DeliverableService

FIX = Path(__file__).resolve().parents[1] / "fixtures" / "mini_repo"


def test_generate_no_docker_dim12_gap():
    svc = DeliverableService()
    out = svc.generate(
        type="gap_analysis",
        situation="Phase 1 current state; Dimension 12 technical operations",
        options={"repo_path": str(FIX)},
    )
    assert "deliverable" in out, out
    gaps = out["deliverable"]["body"]["gaps"]
    recs = out["deliverable"]["body"]["recommendations"]
    for g in gaps:
        desc = (g.get("description") or "").lower()
        refs = " ".join(g.get("framework_refs") or [])
        if "docker" in desc or "compose" in desc:
            assert "12-technical-operations" not in refs and "dimensions/12" not in refs, g
    for r in recs:
        text = (r.get("text") or "").lower()
        refs = " ".join(r.get("framework_refs") or [])
        if "dockerfile" in text or ("compose" in text and "docker" in text):
            assert "12-technical-operations" not in refs, r

from pathlib import Path

from lemo.application.deliverables.service import DeliverableService

FIX = Path(__file__).resolve().parents[1] / "fixtures" / "mini_repo"


def test_phase_dim_situation_yields_concepts():
    svc = DeliverableService()
    out = svc.generate(
        type="gap_analysis",
        situation="Phase 1 and Dimension 12 technical operations readiness",
        options={"repo_path": str(FIX), "write": False},
    )
    concepts = out["deliverable"]["body"].get("in_scope_concepts") or []
    assert concepts, concepts
    joined = " ".join(concepts)
    assert "phase:1" in joined or "dimension:12" in joined, concepts

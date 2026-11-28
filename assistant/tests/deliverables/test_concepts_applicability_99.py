"""009.9: in_scope_concepts must not include out_of_scope applicability scopes."""

from pathlib import Path

from lemo.application.deliverables.service import DeliverableService
from lemo.application.repo_evidence.applicability import reconcile_in_scope_concepts


def test_reconcile_drops_out_of_scope_labels():
    marks = [
        {"scope": "dimension:12", "status": "out_of_scope", "reason": "local-only"},
        {"scope": "phase:5", "status": "out_of_scope", "reason": "local-only"},
    ]
    out = reconcile_in_scope_concepts(
        ["phase:1", "dimension:8", "dimension:9", "dimension:12", "phase:5"],
        marks,
    )
    assert out == ["phase:1", "dimension:8", "dimension:9"]


def test_generate_drops_dim12_when_out_of_scope():
    root = Path(__file__).resolve().parents[3]  # lemo monorepo
    svc = DeliverableService()
    out = svc.generate(
        type="gap_analysis",
        situation=(
            "Engineering readiness Phase 1. Focus on engineering excellence, "
            "business alignment, and technical operations."
        ),
        options={"repo_path": str(root), "write": False},
    )
    body = out["deliverable"]["body"]
    apps = body.get("applicability") or []
    assert any(
        a.get("scope") == "dimension:12" and a.get("status") == "out_of_scope" for a in apps
    )
    concepts = body.get("in_scope_concepts") or []
    assert "dimension:12" not in concepts
    assert "phase:5" not in concepts
    assert "dimension:8" in concepts
    assert "dimension:9" in concepts

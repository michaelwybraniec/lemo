from lemo.application.repo_evidence.applicability import (
    assess_applicability,
    dim12_or_phase5_out_of_scope,
)


def test_local_only_out_of_scope():
    marks = assess_applicability(
        "Dimension 12 and Phase 5 operational readiness",
        [{"path": "README.md", "excerpt": "local stdio MCP; no production deployment"}],
    )
    assert dim12_or_phase5_out_of_scope(marks)
    assert any(m["status"] == "out_of_scope" for m in marks)


def test_production_not_blanket_na():
    marks = assess_applicability(
        "Dimension 12 technical operations for our production kubernetes",
        [{"path": "README.md", "excerpt": "Deployed production service with on-call"}],
    )
    assert not dim12_or_phase5_out_of_scope(marks)
    assert any(m.get("status") == "in_scope" for m in marks)

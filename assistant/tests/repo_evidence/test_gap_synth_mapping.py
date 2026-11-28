"""009 US1: packaging absence must not cite Dimension 12."""

from lemo.application.repo_evidence.gap_synth import synthesize_from_local_evidence
from lemo.application.repo_evidence.mapping import is_dim12_ref, packaging_absence_may_cite_dim12


def test_packaging_absence_rule():
    assert packaging_absence_may_cite_dim12() is False


def test_missing_docker_does_not_emit_dim12_gap():
    evidence = [
        {
            "path": "README.md",
            "kind": "readme",
            "excerpt": "# App\n",
        },
        {
            "path": "package.json",
            "kind": "manifest",
            "excerpt": '{"name":"x","version":"1.0.0","scripts":{"test":"vitest","lint":"eslint ."}}',
        },
    ]
    gaps, _covered, recs = synthesize_from_local_evidence(evidence)
    for g in gaps:
        desc = (g.get("description") or "").lower()
        refs = g.get("framework_refs") or []
        if "docker" in desc or "compose" in desc:
            assert not any(is_dim12_ref(r) for r in refs), g
        assert not (
            any(is_dim12_ref(r) for r in refs)
            and ("docker" in desc or "compose" in desc or "packaging" in desc)
        ), g
    for r in recs:
        text = (r.get("text") or "").lower()
        refs = r.get("framework_refs") or []
        if "dockerfile" in text or "compose" in text:
            assert not any(is_dim12_ref(rpath) for rpath in refs), r

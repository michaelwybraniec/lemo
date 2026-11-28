from pathlib import Path

from lemo.application.deliverables.provenance import derive_in_scope_concepts
from lemo.application.deliverables.service import DeliverableService
from lemo.application.repo_evidence.gap_synth import synthesize_from_local_evidence


def _lemo_root() -> Path:
    return Path(__file__).resolve().parents[3]


def test_keywords_map_to_dims_8_9_12():
    concepts = derive_in_scope_concepts(
        "Phase 1. Focus on engineering excellence, business alignment, and technical operations.",
        hits=[],
    )
    assert "phase:1" in concepts
    assert "dimension:8" in concepts
    assert "dimension:9" in concepts
    assert "dimension:12" in concepts


def test_path_dim_not_added_without_situation():
    class H:
        path = "part-02-organizational-and-management/dimensions/02-roles-responsibilities.md"

    concepts = derive_in_scope_concepts("Phase 1 current state only", hits=[H()])
    assert "phase:1" in concepts
    assert "dimension:2" not in concepts


def test_synth_credits_pyproject_and_packaging():
    gaps, covered, _recs = synthesize_from_local_evidence(
        [
            {
                "path": "assistant/pyproject.toml",
                "kind": "manifest",
                "excerpt": '[project]\nname="x"\n[tool.pytest.ini_options]\naddopts=["--cov-fail-under=80"]\n',
            },
            {"path": "assistant/docker/Dockerfile", "kind": "config", "excerpt": "FROM python\n"},
            {"path": "assistant/docker/compose.yaml", "kind": "config", "excerpt": "services:\n"},
            {"path": "framework/README.md", "kind": "readme", "excerpt": "# Framework\n"},
            {"path": "README.md", "kind": "readme", "excerpt": "# Product\n"},
        ]
    )
    descs = " ".join(c["description"] for c in covered)
    assert "pyproject" in descs.lower()
    assert "packaging" in descs.lower() or "Dockerfile" in descs or "Compose" in descs
    # framework readme must not be the only/sole readme path on covered
    for c in covered:
        paths = c.get("local_evidence_paths") or []
        assert not any(p.startswith("framework/") for p in paths), c
    # no docker→dim12 gap
    for g in gaps:
        refs = " ".join(g.get("framework_refs") or [])
        desc = (g.get("description") or "").lower()
        assert not ("docker" in desc and "12-technical" in refs)


def test_generate_lemo_root_no_framework_evidence():
    svc = DeliverableService()
    out = svc.generate(
        type="gap_analysis",
        situation=(
            "Engineering readiness Phase 1. Focus on engineering excellence, "
            "business alignment, and technical operations."
        ),
        options={"repo_path": str(_lemo_root()), "write": False},
    )
    body = out["deliverable"]["body"]
    paths = [e["path"] for e in body.get("local_evidence") or []]
    assert not any(p.startswith("framework/") for p in paths), paths
    concepts = body.get("in_scope_concepts") or []
    assert "dimension:8" in concepts
    assert "dimension:9" in concepts
    # 9.9: Dim 12 keyword may derive, then applicability drops it when out_of_scope
    assert "dimension:12" not in concepts
    assert "dimension:2" not in concepts
    covered_blob = " ".join(c.get("description") or "" for c in body.get("covered") or []).lower()
    assert "pyproject" in covered_blob or "packaging" in covered_blob or "compose" in covered_blob

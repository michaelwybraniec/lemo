"""008 / 8.7 — local evidence synthesizes concrete gaps."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from lemo.adapters.outputs_fs.store import OutputsFsStore  # noqa: E402
from lemo.application.capabilities.service import CapabilityService  # noqa: E402
from lemo.application.deliverables.service import (  # noqa: E402
    DeliverableService,
    _situation_is_market_heavy,
)
from lemo.application.repo_evidence.gap_synth import (  # noqa: E402
    synthesize_from_framework_scope,
    synthesize_from_local_evidence,
)

FIXTURE = ROOT / "tests" / "fixtures" / "mini_repo"


class _Hit:
    def __init__(self, path: str, text: str = "") -> None:
        self.path = path
        self.text = text


def test_market_heavy_ignores_disclaimer() -> None:
    assert not _situation_is_market_heavy(
        "Phase 1 Dimension 8. No market or competitor claims."
    )
    assert _situation_is_market_heavy("What is today's market share vs competitors?")


def test_synth_from_framework_scope_phase1_dim8() -> None:
    hits = [
        _Hit(
            "part-07-implementation-and-roadmap/phases/01-understand-current-state.md",
            "Phase 1 checklist",
        ),
        _Hit(
            "part-02-organizational-and-management/dimensions/08-engineering-excellence.md",
            "Engineering excellence",
        ),
        _Hit("templates/current-state-assessment.md", "template"),
    ]
    gaps, recs = synthesize_from_framework_scope(
        "Phase 1 understand current state for Dimension 8 Engineering Excellence",
        hits,
        in_scope=["phase:1", "dimension:8"],
    )
    assert len(gaps) >= 4
    descs = " ".join(g["description"].lower() for g in gaps)
    assert "current-state" in descs or "assessment" in descs
    assert "dimension 8" in descs
    assert all(g.get("framework_refs") for g in gaps)
    assert recs
    assert any("repo" in r["text"].lower() for r in recs)


def test_generate_without_repo_has_framework_gaps(tmp_path: Path) -> None:
    class FakeRetrieval:
        def search(self, q: str, top_k: int = 8):  # noqa: ARG002
            return [
                _Hit(
                    "part-07-implementation-and-roadmap/phases/"
                    "01-understand-current-state.md",
                    "Phase 1: understand current state. Checklist: practices inventory.",
                ),
                _Hit(
                    "part-02-organizational-and-management/dimensions/"
                    "08-engineering-excellence.md",
                    "Dimension 8 Engineering Excellence and Delivery.",
                ),
            ]

    out = DeliverableService(
        capabilities=CapabilityService(),
        retrieval=FakeRetrieval(),
        outputs=OutputsFsStore(tmp_path / "outputs"),
    ).generate(
        type="gap_analysis",
        situation=(
            "Phase 1 understand current state for Dimension 8 Engineering Excellence. "
            "No market or competitor claims."
        ),
        options={"write": False, "framework_version": "test"},
    )
    body = out["deliverable"]["body"]
    assert body["gaps"], body
    assert not body.get("local_evidence")
    assert body["recommendations"]
    assert not any(
        "market-size" in (r.get("text") or "").lower() for r in body["recommendations"]
    )
    blob = " ".join(g["description"].lower() for g in body["gaps"])
    blob += " " + " ".join((r.get("text") or "").lower() for r in body["recommendations"])
    assert "repo" in blob or "assessment" in blob


def test_synth_nuxt_like_package_without_tests() -> None:
    pkg = {
        "name": "nuxt-app",
        "private": True,
        "version": "0.0.2",
        "scripts": {"build": "nuxt build", "lint": "eslint .", "dev": "nuxt dev"},
        "dependencies": {"nuxt": "^3.0.0", "@nuxt/content": "3.11.2"},
    }
    evidence = [
        {
            "path": "package.json",
            "kind": "manifest",
            "excerpt": json.dumps(pkg),
        },
        {
            "path": "nuxt.config.ts",
            "kind": "config",
            "excerpt": "export default {}",
        },
    ]
    gaps, covered, recs = synthesize_from_local_evidence(evidence)
    assert gaps
    assert any("test" in g["description"].lower() for g in gaps)
    assert any("Nuxt" in c["description"] or "nuxt" in c["description"].lower() for c in covered)
    assert all(g.get("framework_refs") for g in gaps)
    assert recs


def test_generate_with_fixture_has_concrete_gaps(tmp_path: Path) -> None:
    # Enrich fixture package.json with Nuxt-like scripts (no test)
    # Use a temp copy so we don't mutate shared fixture permanently
    import shutil

    repo = tmp_path / "app"
    shutil.copytree(FIXTURE, repo)
    (repo / "package.json").write_text(
        json.dumps(
            {
                "name": "nuxt-app",
                "private": True,
                "version": "0.0.2",
                "scripts": {
                    "build": "nuxt build",
                    "lint": "eslint .",
                    "format": "prettier --write .",
                },
                "dependencies": {"nuxt": "^3.0.0"},
            },
            indent=2,
        ),
        encoding="utf-8",
    )
    # no README → also a gap
    (repo / "README.md").unlink(missing_ok=True)

    out = DeliverableService(
        capabilities=CapabilityService(),
        outputs=OutputsFsStore(tmp_path / "outputs"),
    ).generate(
        type="gap_analysis",
        situation="Nuxt product; Phase 1 + engineering excellence",
        options={"repo_path": str(repo), "write": False, "framework_version": "test"},
    )
    body = out["deliverable"]["body"]
    assert body["gaps"], body
    assert body["local_evidence"]
    descs = " ".join(g["description"] for g in body["gaps"]).lower()
    assert "test" in descs or "readme" in descs
    covered = " ".join(c["description"] for c in body["covered"])
    assert "nuxt" in covered.lower() or "manifest" in covered.lower()

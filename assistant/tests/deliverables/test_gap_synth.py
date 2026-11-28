"""008 / 8.7 — local evidence synthesizes concrete gaps."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from lemo.adapters.outputs_fs.store import OutputsFsStore  # noqa: E402
from lemo.application.capabilities.service import CapabilityService  # noqa: E402
from lemo.application.deliverables.service import DeliverableService  # noqa: E402
from lemo.application.repo_evidence.gap_synth import (  # noqa: E402
    synthesize_from_local_evidence,
)

FIXTURE = ROOT / "tests" / "fixtures" / "mini_repo"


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

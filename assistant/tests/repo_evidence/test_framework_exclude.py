from pathlib import Path

from lemo.application.repo_evidence.service import RepoEvidenceService

ROOT = Path(__file__).resolve().parents[3].parent  # assistant/ -> maybe wrong
# Use lemo monorepo root
LEMO = Path(__file__).resolve().parents[4]  # tests/repo_evidence -> tests -> assistant -> lemo?


def _lemo_root() -> Path:
    # assistant/tests/repo_evidence/thisfile -> parents[2]=assistant, parents[3]=lemo
    return Path(__file__).resolve().parents[3]


def test_framework_dir_skipped():
    root = _lemo_root()
    assert (root / "framework").is_dir()
    svc = RepoEvidenceService()
    bundle, refuse = svc.collect(str(root))
    assert refuse is None
    paths = [e.path for e in bundle.evidence]
    assert not any(p.startswith("framework/") or "/framework/" in f"/{p}" for p in paths), paths
    assert any(p.startswith("assistant/") for p in paths)

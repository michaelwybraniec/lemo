"""009 US3: depth ≤ 2 allowlist collect."""

from pathlib import Path

from lemo.application.repo_evidence.service import RepoEvidenceService

NEST = Path(__file__).resolve().parents[1] / "fixtures" / "mono_nested"


def test_nested_compose_found():
    svc = RepoEvidenceService()
    bundle, refuse = svc.collect(str(NEST))
    assert refuse is None, refuse
    assert bundle is not None
    paths = [e.path for e in bundle.evidence]
    assert any("compose" in p.lower() or p.lower().endswith("dockerfile") for p in paths), paths
    assert any(p == "README.md" or p.endswith("/README.md") for p in paths)


def test_skips_node_modules(tmp_path: Path):
    (tmp_path / "README.md").write_text("# r\n", encoding="utf-8")
    nm = tmp_path / "node_modules" / "pkg"
    nm.mkdir(parents=True)
    (nm / "package.json").write_text('{"name":"x"}', encoding="utf-8")
    svc = RepoEvidenceService()
    bundle, refuse = svc.collect(str(tmp_path))
    assert refuse is None
    paths = [e.path for e in bundle.evidence]
    assert not any("node_modules" in p for p in paths)

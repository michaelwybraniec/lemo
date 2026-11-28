"""008 US2 — repo_path validation and local_evidence."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from lemo.adapters.outputs_fs.store import OutputsFsStore  # noqa: E402
from lemo.application.capabilities.service import CapabilityService  # noqa: E402
from lemo.application.deliverables.service import DeliverableService  # noqa: E402

FIXTURE = ROOT / "tests" / "fixtures" / "mini_repo"


def _svc(tmp_path: Path) -> DeliverableService:
    return DeliverableService(
        capabilities=CapabilityService(),
        outputs=OutputsFsStore(tmp_path / "outputs"),
    )


def test_repo_path_missing(tmp_path: Path) -> None:
    out = _svc(tmp_path).generate(
        type="gap_analysis",
        situation="Phase 1 current state",
        options={"repo_path": str(tmp_path / "nope"), "write": False},
    )
    assert out["code"] == "repo_path_missing"


def test_repo_path_relative_refused(tmp_path: Path) -> None:
    out = _svc(tmp_path).generate(
        type="gap_analysis",
        situation="Phase 1",
        options={"repo_path": "relative/path", "write": False},
    )
    assert out["code"] == "repo_path_missing"


def test_valid_repo_path_local_evidence(tmp_path: Path) -> None:
    assert FIXTURE.is_dir()
    out = _svc(tmp_path).generate(
        type="gap_analysis",
        situation="Engineering readiness; Phase 1 current state",
        options={
            "repo_path": str(FIXTURE),
            "write": False,
            "framework_version": "test",
        },
    )
    assert "deliverable" in out, out
    body = out["deliverable"]["body"]
    assert body.get("repo_path")
    evidence = body.get("local_evidence") or []
    assert evidence, body
    paths = {e["path"] for e in evidence}
    assert "README.md" in paths or "package.json" in paths
    # framework sources must not include fixture absolute paths
    for src in out["deliverable"]["sources"]:
        assert "mini_repo" not in src.get("path", "")


def test_symlink_escape_forbidden(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    repo.mkdir()
    outside = tmp_path / "secret.txt"
    outside.write_text("secret", encoding="utf-8")
    link = repo / "README.md"
    link.symlink_to(outside)
    out = _svc(tmp_path).generate(
        type="gap_analysis",
        situation="assess",
        options={"repo_path": str(repo), "write": False},
    )
    assert out["code"] == "repo_path_forbidden"

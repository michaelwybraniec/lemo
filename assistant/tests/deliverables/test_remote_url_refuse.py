"""008 US1 — refuse bare remote URL; no INDEX append."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from lemo.adapters.outputs_fs.store import OutputsFsStore  # noqa: E402
from lemo.application.capabilities.service import CapabilityService  # noqa: E402
from lemo.application.deliverables.service import DeliverableService  # noqa: E402
from lemo.domain.deliverables.refuse import REMOTE_REPO_URL_WITHOUT_PATH  # noqa: E402


def test_refuse_github_url_without_repo_path(tmp_path: Path) -> None:
    out_dir = tmp_path / "outputs"
    svc = DeliverableService(
        capabilities=CapabilityService(),
        outputs=OutputsFsStore(out_dir),
    )
    result = svc.generate(
        type="gap_analysis",
        situation="Assess https://github.com/org/private-app for today's markets",
        options={"write": True},
    )
    assert result["code"] == REMOTE_REPO_URL_WITHOUT_PATH
    assert "repo_path" in result["message"].lower() or "local" in result["message"].lower()
    assert "deliverable" not in result
    index = out_dir / "INDEX.json"
    assert not index.exists() or json.loads(index.read_text()) == []


def test_url_with_repo_path_does_not_refuse_for_url(tmp_path: Path) -> None:
    """US1: presence of repo_path skips remote-URL refuse (path validity is 8.2)."""
    svc = DeliverableService(
        capabilities=CapabilityService(),
        outputs=OutputsFsStore(tmp_path / "outputs"),
    )
    result = svc.generate(
        type="gap_analysis",
        situation="Assess https://github.com/org/app",
        options={
            "repo_path": str(tmp_path / "missing-checkout"),
            "write": False,
            "framework_version": "test",
        },
    )
    # Must not be remote_repo_url_without_path — path validity is separate (8.2)
    assert result.get("code") != REMOTE_REPO_URL_WITHOUT_PATH
    assert result.get("code") == "repo_path_missing" or "deliverable" in result

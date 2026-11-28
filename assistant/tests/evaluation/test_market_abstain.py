"""008 US5 — market-heavy situations abstain without inventing research."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from lemo.adapters.outputs_fs.store import OutputsFsStore  # noqa: E402
from lemo.application.capabilities.service import CapabilityService  # noqa: E402
from lemo.application.deliverables.service import DeliverableService  # noqa: E402


def test_market_only_without_retrieval_abstains(tmp_path: Path) -> None:
    svc = DeliverableService(
        capabilities=CapabilityService(),
        outputs=OutputsFsStore(tmp_path / "outputs"),
        retrieval=None,
    )
    out = svc.generate(
        type="gap_analysis",
        situation="How do we win today's markets against competitors and grow market share?",
        options={"write": False, "framework_version": "test"},
    )
    assert "deliverable" in out
    text = " ".join(
        r["text"] for r in out["deliverable"]["body"]["recommendations"]
    ).lower()
    assert "abstain" in text
    assert "market-size" in text or "market" in text
    # Must not invent numeric market claims
    assert "$" not in text
    assert "%" not in text


def test_non_market_empty_retrieval_generic_abstain(tmp_path: Path) -> None:
    svc = DeliverableService(
        capabilities=CapabilityService(),
        outputs=OutputsFsStore(tmp_path / "outputs"),
        retrieval=None,
    )
    out = svc.generate(
        type="gap_analysis",
        situation="Clarify our incident on-call ownership",
        options={"write": False, "framework_version": "test"},
    )
    text = " ".join(
        r["text"] for r in out["deliverable"]["body"]["recommendations"]
    ).lower()
    assert "abstain from invented gaps" in text

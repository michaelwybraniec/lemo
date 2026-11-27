"""GapAnalysis generate / validate / render."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from lemo.adapters.outputs_fs.store import OutputsFsStore  # noqa: E402
from lemo.application.capabilities.service import CapabilityService  # noqa: E402
from lemo.application.deliverables.service import DeliverableService  # noqa: E402


def test_generate_gap_analysis_writes_and_validates(tmp_path: Path) -> None:
    out = OutputsFsStore(tmp_path / "outputs")
    svc = DeliverableService(capabilities=CapabilityService(), outputs=out)
    result = svc.generate(
        type="gap_analysis",
        situation="understand current state for agentic adoption",
        options={"write": True, "framework_version": "test"},
    )
    assert "code" not in result or result.get("code") is None
    d = result["deliverable"]
    assert d["type"] == "gap_analysis"
    assert d["sensitivity"] in ("public", "internal", "confidential")
    assert "situation" in d["body"]
    assert result["paths"].get("json")
    assert Path(result["paths"]["json"]).is_file()
    assert Path(result["paths"]["md"]).is_file()
    assert result["validation"]["ok"] is True
    # grounding reported separately
    assert "grounding_ok" in result


def test_generate_refuses_non_e2e_type(tmp_path: Path) -> None:
    svc = DeliverableService(
        capabilities=CapabilityService(),
        outputs=OutputsFsStore(tmp_path / "outputs"),
    )
    out = svc.generate(type="assessment", situation="x")
    assert out["code"] == "unsupported_type"


def test_validate_rejects_invalid(tmp_path: Path) -> None:
    svc = DeliverableService(outputs=OutputsFsStore(tmp_path / "outputs"))
    bad = svc.validate(json_obj={"type": "gap_analysis", "title": "x"})
    assert bad.ok is False
    assert bad.errors

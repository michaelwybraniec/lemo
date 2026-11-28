from pathlib import Path

from lemo.application.deliverables.provenance import read_framework_version
from lemo.application.deliverables.service import DeliverableService

FIX = Path(__file__).resolve().parents[1] / "fixtures" / "mini_repo"


def test_read_manifest_version():
    ver, note = read_framework_version()
    assert ver != "unknown", note
    assert note is None


def test_generate_uses_manifest_version():
    svc = DeliverableService()
    out = svc.generate(
        type="gap_analysis",
        situation="Phase 1 current state",
        options={"repo_path": str(FIX), "write": False},
    )
    assert out["deliverable"]["framework_version"] != "unknown"


def test_options_override_version():
    svc = DeliverableService()
    out = svc.generate(
        type="gap_analysis",
        situation="Phase 1 current state",
        options={
            "repo_path": str(FIX),
            "write": False,
            "framework_version": "9.9-test",
        },
    )
    assert out["deliverable"]["framework_version"] == "9.9-test"

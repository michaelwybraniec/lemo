"""012 MCP Builder–style read-only Q/A — verifiable against live registry."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from lemo.adapters.mcp_stdio.catalogue import registry_names  # noqa: E402
from lemo.application.diagnostics.service import assert_framework_readonly  # noqa: E402
from lemo.application.health import IMPLEMENTED_TOOLS  # noqa: E402

FIX = Path(__file__).parent / "fixtures" / "mcp_readonly_012" / "qa.json"


def test_mcp_readonly_answers_match_registry() -> None:
    data = json.loads(FIX.read_text(encoding="utf-8"))
    live = registry_names()
    assert live == frozenset(IMPLEMENTED_TOOLS)
    pairs = data["qa_pairs"]
    assert len(pairs) >= 5
    for qa in pairs:
        answer = qa["answer"]
        assert answer in live, f"{qa['id']}: {answer} not in registry"


def test_mcp_readonly_does_not_require_framework_write(tmp_path: Path) -> None:
    # Fixture evaluation is read-only w.r.t. framework authority
    fw = tmp_path / "framework"
    fw.mkdir()
    (fw / "MANIFEST.json").write_text("{}", encoding="utf-8")
    # outputs outside framework — must not write into framework_root
    target = tmp_path / "outputs" / "note.txt"
    target.parent.mkdir()
    target.write_text("ok", encoding="utf-8")
    assert_framework_readonly(target, fw)
    data = json.loads(FIX.read_text(encoding="utf-8"))
    assert data["qa_pairs"]
    assert_framework_readonly(target, fw)

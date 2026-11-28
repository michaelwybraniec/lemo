"""DeliverableService edge paths — errors, path validate, sensitivity clamp."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from lemo.adapters.outputs_fs.store import OutputsFsStore  # noqa: E402
from lemo.application.capabilities.service import CapabilityService  # noqa: E402
from lemo.application.deliverables.service import DeliverableService  # noqa: E402
from lemo.domain.deliverables.models import Deliverable  # noqa: E402
from lemo.domain.grounding.models import GroundingResult  # noqa: E402


class _BoomRetrieval:
    def search(self, *args: Any, **kwargs: Any) -> list[Any]:
        raise RuntimeError("index down")


class _Hit:
    path = "overview/when-to-reach.md"
    text = "Reach for the framework when adopting practices."
    heading_path = ["Overview"]
    chunk_id = "c1"
    manifest_id = "when-to-reach"


class _HitRetrieval:
    def search(self, *args: Any, **kwargs: Any) -> list[Any]:
        return [_Hit()]


class _BoomGrounding:
    def ground(self, topic: str) -> GroundingResult:
        raise RuntimeError("grounding failed")


class _OkGrounding:
    def ground(self, topic: str) -> GroundingResult:
        return GroundingResult(status="covered")


class _ForbiddenOutputs(OutputsFsStore):
    def write_deliverable(self, *args: Any, **kwargs: Any) -> dict[str, str]:
        raise PermissionError("export_path_forbidden: blocked")


def test_validate_no_json_and_unknown_schema(tmp_path: Path) -> None:
    svc = DeliverableService(outputs=OutputsFsStore(tmp_path / "outputs"))
    empty = svc.validate()
    assert empty.ok is False
    assert "no json" in empty.errors[0]["message"]

    unknown = svc.validate(json_obj={"type": "not_a_real_type", "id": "x"})
    assert unknown.ok is False
    assert "no schema" in unknown.errors[0]["message"]


def test_validate_from_path_with_sources(tmp_path: Path) -> None:
    out = OutputsFsStore(tmp_path / "outputs")
    svc = DeliverableService(capabilities=CapabilityService(), outputs=out)
    result = svc.generate(
        type="gap_analysis",
        situation="s",
        options={"write": True, "framework_version": "t"},
    )
    path = result["paths"]["json"]
    # inject sources so grounding_ok True branch runs on re-validate
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    data["sources"] = [{"path": "overview/x.md"}]
    Path(path).write_text(json.dumps(data), encoding="utf-8")
    ok = svc.validate(path=path)
    assert ok.ok is True
    assert ok.grounding_ok is True


def test_generate_retrieval_exception_and_bad_sensitivity(tmp_path: Path) -> None:
    svc = DeliverableService(
        capabilities=CapabilityService(),
        retrieval=_BoomRetrieval(),  # type: ignore[arg-type]
        outputs=OutputsFsStore(tmp_path / "outputs"),
    )
    result = svc.generate(
        type="gap_analysis",
        situation="anything",
        options={"write": False, "sensitivity": "top-secret"},
    )
    assert result["deliverable"]["sensitivity"] == "internal"
    assert result["grounding_ok"] is False


def test_generate_with_hits_and_grounding(tmp_path: Path) -> None:
    svc = DeliverableService(
        capabilities=CapabilityService(),
        retrieval=_HitRetrieval(),  # type: ignore[arg-type]
        grounding=_OkGrounding(),  # type: ignore[arg-type]
        outputs=OutputsFsStore(tmp_path / "outputs"),
    )
    result = svc.generate(
        type="gap_analysis",
        situation="when to reach framework",
        options={"write": False, "framework_version": "t"},
    )
    # 009: retrieval hits land in framework_context, not covered
    assert result["deliverable"]["body"]["framework_context"]
    assert result["deliverable"]["sources"]
    assert result["grounding_ok"] is True
    assert any("grounding_status" in n for n in result["grounding_notes"])


def test_generate_grounding_exception_and_export_forbidden(tmp_path: Path) -> None:
    svc = DeliverableService(
        capabilities=CapabilityService(),
        retrieval=_HitRetrieval(),  # type: ignore[arg-type]
        grounding=_BoomGrounding(),  # type: ignore[arg-type]
        outputs=_ForbiddenOutputs(tmp_path / "outputs"),
    )
    result = svc.generate(
        type="gap_analysis",
        situation="when to reach",
        options={"write": True, "framework_version": "t"},
    )
    assert result.get("code") == "export_path_forbidden"
    assert "deliverable" in result


def test_outputs_rejects_presentation_path(tmp_path: Path) -> None:
    store = OutputsFsStore(tmp_path / "outputs")
    # Path is under outputs root but still forbidden when it nests presentation/
    nested = tmp_path / "outputs" / "presentation" / "deck.html"
    nested.parent.mkdir(parents=True)
    with __import__("pytest").raises(PermissionError, match="export_path_forbidden"):
        store.assert_allowed(nested)


def test_deliverable_from_dict_roundtrip() -> None:
    d = Deliverable(
        id="1",
        type="gap_analysis",
        title="t",
        created_at="2026-11-27T00:00:00Z",
        framework_version="t",
        sensitivity="public",
        generator_version="v0",
        sources=[],
        body={"situation": "s"},
    )
    assert Deliverable.from_dict(d.to_dict()).id == "1"

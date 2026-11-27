"""Rebuild concepts + relationships from MANIFEST + 002 artifacts."""

from __future__ import annotations

import json
import re
from pathlib import Path

from lemo.application.retrieval.paths import ASSISTANT_ROOT
from lemo.domain.catalogue.models import (
    KIND_TO_TYPE,
    CatalogueConcept,
    RebuildReport,
    Relationship,
)

DEFAULT_INSPECTION = ASSISTANT_ROOT / "docs" / "framework-inspection.md"
DEFAULT_INVENTORY = ASSISTANT_ROOT / "docs" / "framework-inventory"


def map_type(manifest_kind: str) -> str:
    return KIND_TO_TYPE.get(manifest_kind, "other")


def rebuild_catalogue(
    *,
    framework_root: str | Path,
    inspection_dir: str | Path | None = None,
    inventory_dir: str | Path | None = None,
) -> tuple[list[CatalogueConcept], list[Relationship], RebuildReport]:
    fw = Path(framework_root)
    inspection = Path(inspection_dir) if inspection_dir else DEFAULT_INSPECTION
    inventory = Path(inventory_dir) if inventory_dir else DEFAULT_INVENTORY

    if not inspection.is_file() and not (inventory / "manifest-summary.md").is_file():
        return [], [], RebuildReport(
            code="seed_blocked",
            message="002 inspection artifacts missing",
        )

    manifest_path = fw / "MANIFEST.json"
    if not manifest_path.is_file():
        return [], [], RebuildReport(
            code="seed_blocked",
            message=f"MANIFEST.json not found under {fw}",
        )

    data = json.loads(manifest_path.read_text(encoding="utf-8"))
    nodes = data.get("nodes") or []
    version = str(data.get("version") or "")

    concepts: list[CatalogueConcept] = []
    by_id: dict[str, dict] = {}
    for n in nodes:
        if not isinstance(n, dict) or not n.get("id"):
            continue
        nid = str(n["id"])
        by_id[nid] = n
        kind = str(n.get("kind") or "other")
        path = str(n.get("path") or n.get("file") or "")
        label = str(n.get("label") or nid)
        concepts.append(
            CatalogueConcept(
                id=nid,
                type=map_type(kind),
                label=label,
                source_path=path,
                manifest_kind=kind,
                framework_version=version or None,
                metadata={"parent": n.get("parent")},
            )
        )

    rels: list[Relationship] = []
    # Explicit parent_of from MANIFEST parent links
    for n in nodes:
        if not isinstance(n, dict):
            continue
        child = n.get("id")
        parent = n.get("parent")
        if child and parent:
            rid = f"parent:{parent}->{child}"
            rels.append(
                Relationship(
                    id=rid,
                    from_id=str(parent),
                    to_id=str(child),
                    type="parent_of",
                    provenance="explicit",
                    label_for_ui=f"{parent} parent_of {child}",
                    evidence_path="MANIFEST.json",
                )
            )

    # Inferred related_to from framework-map-relations sample (002 inventory)
    samples = inventory / "relationship-samples.md"
    if samples.is_file():
        text = samples.read_text(encoding="utf-8")
        block = re.search(
            r"```framework-map-relations\s*(.*?)```",
            text,
            flags=re.S,
        )
        if block:
            dim_by_num: dict[int, str] = {}
            phase_by_num: dict[int, str] = {}
            for cid in by_id:
                dm = re.fullmatch(r"dim-(\d+)", cid)
                if dm:
                    dim_by_num[int(dm.group(1))] = cid
                pm = re.fullmatch(r"phase-(\d+)", cid)
                if pm:
                    phase_by_num[int(pm.group(1))] = cid

            for line in block.group(1).splitlines():
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                if ":" not in line:
                    continue
                left, right = line.split(":", 1)
                try:
                    phase_n = int(left.strip())
                except ValueError:
                    continue
                phase_id = phase_by_num.get(phase_n)
                if not phase_id:
                    continue
                for part in right.split(","):
                    part = part.strip()
                    if not part:
                        continue
                    try:
                        dim_n = int(part)
                    except ValueError:
                        continue
                    dim_id = dim_by_num.get(dim_n)
                    if not dim_id:
                        continue
                    rid = f"inferred:{phase_id}->{dim_id}"
                    rels.append(
                        Relationship(
                            id=rid,
                            from_id=phase_id,
                            to_id=dim_id,
                            type="related_to",
                            provenance="inferred",
                            label_for_ui=f"{phase_id} related_to {dim_id} (inferred)",
                            evidence_path="overview/framework-map.md",
                            evidence_quote=line,
                            confidence=0.6,
                        )
                    )

    report = RebuildReport(
        concepts=len(concepts),
        relationships=len(rels),
        message="ok",
    )
    return concepts, rels, report

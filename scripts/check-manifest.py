#!/usr/bin/env python3
"""Validate framework/MANIFEST.json paths and structure."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FW = ROOT / "framework"
MANIFEST = FW / "MANIFEST.json"


def main() -> int:
    if not MANIFEST.exists():
        print(f"ERROR: missing {MANIFEST.relative_to(ROOT)}")
        return 1

    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    nodes = data.get("nodes")
    if not isinstance(nodes, list) or not nodes:
        print("ERROR: manifest.nodes must be a non-empty list")
        return 1

    errors: list[str] = []
    ids: set[str] = set()
    for i, node in enumerate(nodes):
        if not isinstance(node, dict):
            errors.append(f"nodes[{i}] is not an object")
            continue
        nid = node.get("id")
        path = node.get("path")
        if not nid or not isinstance(nid, str):
            errors.append(f"nodes[{i}] missing id")
            continue
        if nid in ids:
            errors.append(f"duplicate id: {nid}")
        ids.add(nid)
        if not path or not isinstance(path, str):
            errors.append(f"{nid}: missing path")
            continue
        full = FW / path
        if not full.is_file():
            errors.append(f"{nid}: path not found: framework/{path}")

    for node in nodes:
        if not isinstance(node, dict):
            continue
        parent = node.get("parent")
        if parent and parent not in ids:
            errors.append(f"{node.get('id')}: parent '{parent}' not in manifest")

    rel = data.get("relationsFile")
    if rel:
        rel_path = FW / rel
        if not rel_path.is_file():
            errors.append(f"relationsFile not found: framework/{rel}")

    if errors:
        print(f"MANIFEST check failed ({len(errors)} issue(s)):")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(f"OK — {len(nodes)} nodes, all paths resolve under framework/")
    return 0


if __name__ == "__main__":
    sys.exit(main())

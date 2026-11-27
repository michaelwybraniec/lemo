"""SC-002 / FR-P3-006 — domain must not import MCP or chromadb."""

from __future__ import annotations

import ast
from pathlib import Path

DOMAIN = Path(__file__).resolve().parents[2] / "src" / "lemo" / "domain"
FORBIDDEN = ("mcp", "MCP", "chromadb", "sentence_transformers")


def test_domain_has_no_forbidden_imports() -> None:
    offenders: list[str] = []
    for path in DOMAIN.rglob("*.py"):
        tree = ast.parse(path.read_text(), filename=str(path))
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    if any(f in alias.name for f in FORBIDDEN):
                        offenders.append(f"{path}:{alias.name}")
            elif isinstance(node, ast.ImportFrom):
                mod = node.module or ""
                if any(f in mod for f in FORBIDDEN):
                    offenders.append(f"{path}:{mod}")
                # also ban importing adapters from domain
                if mod.startswith("lemo.adapters") or mod.startswith("adapters"):
                    offenders.append(f"{path}:adapter-import:{mod}")
    assert not offenders, offenders

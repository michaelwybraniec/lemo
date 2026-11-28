"""Dimension mapping rules for local-evidence synthesis (009).

Packaging filenames (Dockerfile, compose*.yml) MUST NOT map to Dimension 12
framework refs. Dimension 12 covers ownership, monitoring/observability,
severity/escalation, recovery/DR, runbooks, and post-incident learning.
"""

from __future__ import annotations

REF_DIM_12 = (
    "part-02-organizational-and-management/dimensions/12-technical-operations.md"
)

PACKAGING_BASENAMES = frozenset(
    {
        "dockerfile",
        "docker-compose.yml",
        "docker-compose.yaml",
        "compose.yml",
        "compose.yaml",
    }
)


def is_dim12_ref(path: str) -> bool:
    p = (path or "").replace("\\", "/")
    return "12-technical-operations" in p or p.endswith("dimensions/12-technical-operations.md")


def packaging_absence_may_cite_dim12() -> bool:
    """Always False — packaging absence is not Dimension 12 evidence."""
    return False


def refs_are_dim12_only(framework_refs: list[str] | None) -> bool:
    refs = [r for r in (framework_refs or []) if r]
    return bool(refs) and all(is_dim12_ref(r) for r in refs)

"""Applicability marks for gap_analysis (009 US5)."""

from __future__ import annotations

import re
from typing import Any

_LOCAL_ONLY = re.compile(
    r"local\s+stdio|stdio\s+mcp|no production|not deployed|workstation|"
    r"local-only|local only|developer workstation|no hosted service|"
    r"no production deployment",
    re.I,
)

_PROD_HINTS = re.compile(
    r"\bproduction\b|\bprod\b|\bon-call\b|\bkubernetes\b|\bk8s\b|"
    r"\bdeployed service\b|\bproduction deployment\b",
    re.I,
)

REF_DIM_12 = (
    "part-02-organizational-and-management/dimensions/12-technical-operations.md"
)
REF_PHASE_05 = (
    "part-07-implementation-and-roadmap/phases/05-introduce-operational-readiness.md"
)


def _evidence_text(local_evidence: list[dict[str, Any]]) -> str:
    parts: list[str] = []
    for e in local_evidence:
        parts.append(str(e.get("excerpt") or ""))
        parts.append(str(e.get("path") or ""))
        parts.append(str(e.get("note") or ""))
    return "\n".join(parts)


def assess_applicability(
    situation: str,
    local_evidence: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    """Return applicability marks; may be empty when no signal."""
    blob = f"{situation}\n{_evidence_text(local_evidence)}"
    marks: list[dict[str, Any]] = []

    local_only = bool(_LOCAL_ONLY.search(blob))
    prod_shaped = bool(_PROD_HINTS.search(blob)) and not local_only

    asks_ops = bool(
        re.search(r"dimension\s*12|\bdim\s*12\b|phase\s*5|operational readiness", situation, re.I)
    )

    if local_only and not prod_shaped:
        reason = (
            "Product evidence/situation indicates a local-only / non-production tool; "
            "Dimension 12 and Phase 5 production-ops maturity are out of scope"
        )
        marks.append(
            {
                "scope": "dimension:12",
                "status": "out_of_scope",
                "reason": reason,
                "framework_refs": [REF_DIM_12],
            }
        )
        marks.append(
            {
                "scope": "phase:5",
                "status": "out_of_scope",
                "reason": reason,
                "framework_refs": [REF_PHASE_05],
            }
        )
        return marks

    if asks_ops and not prod_shaped and not local_only:
        marks.append(
            {
                "scope": "dimension:12",
                "status": "unknown",
                "reason": (
                    "Ownership/monitoring/severity/recover not evidenced in allowlisted "
                    "files — abstain rather than invent"
                ),
                "framework_refs": [REF_DIM_12],
            }
        )
    elif asks_ops and prod_shaped:
        marks.append(
            {
                "scope": "dimension:12",
                "status": "in_scope",
                "reason": "Situation/evidence suggests production operations are relevant",
                "framework_refs": [REF_DIM_12],
            }
        )
    return marks


def dim12_or_phase5_out_of_scope(marks: list[dict[str, Any]]) -> bool:
    return any(
        m.get("status") == "out_of_scope"
        and (
            str(m.get("scope") or "").startswith("dimension:12")
            or str(m.get("scope") or "").startswith("phase:5")
        )
        for m in marks
    )


def reconcile_in_scope_concepts(
    concepts: list[str],
    marks: list[dict[str, Any]],
) -> list[str]:
    """Drop concept labels whose scope is marked out_of_scope in applicability."""
    blocked: set[str] = set()
    for m in marks:
        if m.get("status") != "out_of_scope":
            continue
        scope = str(m.get("scope") or "").strip()
        if not scope:
            continue
        blocked.add(scope)
        # also block bare aliases if present
        if scope.startswith("dimension:"):
            blocked.add(scope)
        if scope.startswith("phase:"):
            blocked.add(scope)
    if not blocked:
        return list(concepts)
    return [c for c in concepts if c not in blocked]


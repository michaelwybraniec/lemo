"""Synthesize Phase 1 / Dimensions gaps from thin local evidence (008 / 8.7)
and from framework scope when no repo is bound (Phase 1 assessment spine)."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

# Framework paths — must stay within indexed framework Markdown
REF_PHASE_01 = "part-07-implementation-and-roadmap/phases/01-understand-current-state.md"
REF_PHASE_03 = "part-07-implementation-and-roadmap/phases/03-define-engineering-standards.md"
REF_DIM_08 = (
    "part-02-organizational-and-management/dimensions/08-engineering-excellence.md"
)
REF_DIM_09 = (
    "part-02-organizational-and-management/dimensions/09-business-alignment.md"
)
REF_SCORECARD = "overview/maturity-scorecard.md"
# Dimension 12 refs: use mapping.is_dim12_ref / ownership-ops signals only (009 US1).
# Do not map missing Dockerfile/compose to Dim 12.
REF_TPL = "templates/current-state-assessment.md"

_PHASE_RE = re.compile(r"\bphase\s*([0-9]+)\b", re.I)
_DIM_RE = re.compile(r"\b(?:dimension|dim)\s*([0-9]+)\b", re.I)



def _is_framework_path(path: str) -> bool:
    return "framework" in Path(path).parts


def _hit_paths(hits: list[Any]) -> list[str]:
    paths: list[str] = []
    for h in hits:
        path = getattr(h, "path", None) or (h.get("path") if isinstance(h, dict) else "") or ""
        if path and path not in paths:
            paths.append(path)
    return paths


def _refs_prefer(*preferred: str, available: list[str]) -> list[str]:
    """Keep preferred refs that appear in retrieval (or fall back to preferred)."""
    avail_l = {p.replace("\\", "/").lower(): p for p in available}
    out: list[str] = []
    for pref in preferred:
        key = pref.replace("\\", "/").lower()
        match = avail_l.get(key)
        if match:
            out.append(match)
        elif any(key.split("/")[-1] in a.lower() for a in available):
            for a in available:
                if key.split("/")[-1] in a.replace("\\", "/").lower():
                    out.append(a)
                    break
        else:
            out.append(pref)
    # de-dupe preserve order
    seen: set[str] = set()
    uniq: list[str] = []
    for r in out:
        if r not in seen:
            seen.add(r)
            uniq.append(r)
    return uniq[:4]


def synthesize_from_framework_scope(
    situation: str,
    hits: list[Any],
    *,
    in_scope: list[str] | None = None,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Assessment gaps + recommendations when no repo evidence is bound.

    Does **not** invent product maturity scores. It turns Phase 1 / Dimension
    checklist obligations into explicit open gaps the operator must evidence.
    """
    gaps: list[dict[str, Any]] = []
    recommendations: list[dict[str, Any]] = []
    if not hits:
        return gaps, recommendations

    available = _hit_paths(hits)
    scope = {s.lower() for s in (in_scope or [])}
    low = situation or ""
    phases = {int(m.group(1)) for m in _PHASE_RE.finditer(low)}
    dims = {int(m.group(1)) for m in _DIM_RE.finditer(low)}
    if "phase:1" in scope or re.search(r"current[\s-]*state", low, re.I):
        phases.add(1)
    if "dimension:8" in scope or re.search(r"engineering\s+excellence", low, re.I):
        dims.add(8)
    for s in scope:
        if s.startswith("phase:"):
            try:
                phases.add(int(s.split(":", 1)[1]))
            except ValueError:
                pass
        if s.startswith("dimension:"):
            try:
                dims.add(int(s.split(":", 1)[1]))
            except ValueError:
                pass

    wants_p1 = 1 in phases or not phases  # default Phase 1 spine when scoped vaguely
    wants_d8 = 8 in dims

    if wants_p1:
        p1_refs = _refs_prefer(REF_PHASE_01, REF_TPL, available=available)
        gaps.append(
            {
                "description": (
                    "Current-state assessment artifact not started — Phase 1 requires "
                    "a written baseline (template), not only retrieved framework passages"
                ),
                "framework_refs": p1_refs,
                "severity": "high",
            }
        )
        gaps.append(
            {
                "description": (
                    "Named assessment owner not confirmed — Phase 1 entry criteria call "
                    "for an EM/platform lead accountable for interviews and the write-up"
                ),
                "framework_refs": _refs_prefer(REF_PHASE_01, available=available),
                "severity": "high",
            }
        )
        gaps.append(
            {
                "description": (
                    "Practices inventory missing — Phase 1 checklist expects branching, "
                    "review, testing, and release practices captured per major team"
                ),
                "framework_refs": _refs_prefer(REF_PHASE_01, REF_DIM_08, available=available),
                "severity": "high",
            }
        )
        gaps.append(
            {
                "description": (
                    "No local repo bound — Phase 1 cannot cite product evidence "
                    "(README, manifests, CI) until an absolute assessment path is attached"
                ),
                "framework_refs": _refs_prefer(REF_PHASE_01, REF_TPL, available=available),
                "severity": "medium",
            }
        )

    if wants_d8:
        d8_refs = _refs_prefer(REF_DIM_08, REF_PHASE_03, REF_SCORECARD, available=available)
        gaps.append(
            {
                "description": (
                    "Dimension 8 baseline not evidenced — testing expectations, code review "
                    "requirements, and Definition of Done are not yet recorded with one "
                    "concrete example each (maturity scorecard rule)"
                ),
                "framework_refs": d8_refs,
                "severity": "high",
            }
        )
        gaps.append(
            {
                "description": (
                    "AI-generated code verification posture unknown — Dimension 8 requires "
                    "explicit verification expectations when AI increases implementation speed"
                ),
                "framework_refs": _refs_prefer(REF_DIM_08, available=available),
                "severity": "medium",
            }
        )
        gaps.append(
            {
                "description": (
                    "Quality / delivery outcomes not monitored — Dimension 8 asks teams to "
                    "track quality and delivery signals, not only local coding preferences"
                ),
                "framework_refs": _refs_prefer(REF_DIM_08, REF_SCORECARD, available=available),
                "severity": "medium",
            }
        )

    if gaps:
        recommendations.append(
            {
                "text": (
                    "Open the current-state assessment template and fill owner, date, and "
                    "Dimension 8 evidence rows before Phase 2 alignment"
                ),
                "kind": "framework_recommendation",
                "framework_refs": _refs_prefer(REF_TPL, REF_PHASE_01, available=available),
            }
        )
        recommendations.append(
            {
                "text": (
                    "Bind a local product repo path, then re-generate so Covered (repo) "
                    "and gaps can cite allowlisted manifests and configs"
                ),
                "kind": "framework_recommendation",
                "framework_refs": _refs_prefer(REF_PHASE_01, available=available),
            }
        )
        if wants_d8:
            recommendations.append(
                {
                    "text": (
                        "For each Dimension 8 claim, demand one concrete evidence example; "
                        "if evidence is only a plan or slide, score at most level 1"
                    ),
                    "kind": "framework_recommendation",
                    "framework_refs": _refs_prefer(
                        REF_SCORECARD, REF_DIM_08, available=available
                    ),
                }
            )

    return gaps, recommendations


def _by_basename(by_path: dict[str, dict[str, Any]], basename: str) -> dict[str, Any] | None:
    target = basename.lower()
    for path, entry in by_path.items():
        if Path(path).name.lower() == target:
            return entry
    return None


def synthesize_from_local_evidence(
    local_evidence: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]]]:
    """Return (gaps, covered_extra, recommendations) from allowlisted evidence."""
    by_path = {str(e.get("path") or ""): e for e in local_evidence}
    gaps: list[dict[str, Any]] = []
    covered: list[dict[str, Any]] = []
    recommendations: list[dict[str, Any]] = []

    pkg = _parse_package_json(_by_basename(by_path, "package.json"))
    has_readme = any(
        Path(p).name.lower().startswith("readme") and not _is_framework_path(p)
        for p in by_path
    )
    has_nuxt_config = any(Path(p).name.lower().startswith("nuxt.config") for p in by_path)
    pyproject_paths = [
        p for p in by_path if Path(p).name.lower() == "pyproject.toml" and not _is_framework_path(p)
    ]
    packaging_paths = [
        p
        for p in by_path
        if Path(p).name.lower()
        in {
            "dockerfile",
            "docker-compose.yml",
            "docker-compose.yaml",
            "compose.yml",
            "compose.yaml",
        }
        and not _is_framework_path(p)
    ]
    # --- Covered: current-state stack signals (Phase 1) ---
    if pkg:
        name = pkg.get("name") or "unnamed"
        ver = pkg.get("version") or "?"
        deps = {**(pkg.get("dependencies") or {}), **(pkg.get("devDependencies") or {})}
        stack_bits = []
        if "nuxt" in deps:
            stack_bits.append(f"Nuxt ({deps.get('nuxt')})")
        if "@nuxt/content" in deps:
            stack_bits.append("@nuxt/content")
        if not stack_bits and deps:
            stack_bits.append(f"{len(deps)} declared dependencies")
        covered.append(
            {
                "description": (
                    f"Local product manifest present: {name}@{ver}"
                    + (f" — stack: {', '.join(stack_bits)}" if stack_bits else "")
                ),
                "framework_refs": [REF_PHASE_01, REF_TPL],
                "local_evidence_paths": [
                    p
                    for p in by_path
                    if Path(p).name.lower() == "package.json" and not _is_framework_path(p)
                ] or ["package.json"],
            }
        )
        scripts = pkg.get("scripts") or {}
        quality = [s for s in ("lint", "lint:fix", "format", "format:check") if s in scripts]
        if quality:
            covered.append(
                {
                    "description": (
                        "Root scripts include quality gates: " + ", ".join(quality)
                    ),
                    "framework_refs": [REF_DIM_08, REF_PHASE_03],
                    "local_evidence_paths": [
                        p for p in by_path if "package.json" in p.lower()
                    ] or ["package.json"],
                }
            )
    elif has_nuxt_config:
        covered.append(
            {
                "description": "Nuxt config present at repo root (manifest not in allowlist hit)",
                "framework_refs": [REF_PHASE_01],
                "local_evidence_paths": [
                    p for p in by_path if "nuxt.config" in p.lower()
                ],
            }
        )

    if has_readme:
        covered.append(
            {
                "description": "README present at repo root — baseline product documentation signal",
                "framework_refs": [REF_PHASE_01, REF_TPL],
                "local_evidence_paths": [
                    p
                    for p in by_path
                    if Path(p).name.lower().startswith("readme") and not _is_framework_path(p)
                ] or ["README.md"],
            }
        )

    if pyproject_paths:
        covered.append(
            {
                "description": (
                    "Python package manifest present (pyproject.toml) — Phase 1 stack / "
                    "tooling signal"
                ),
                "framework_refs": [REF_PHASE_01, REF_TPL],
                "local_evidence_paths": pyproject_paths,
            }
        )
        # Light quality-gate signal from excerpt if pytest/cov mentioned
        excerpt = (by_path[pyproject_paths[0]].get("excerpt") or "").lower()
        if "pytest" in excerpt or "cov-fail-under" in excerpt or "--cov" in excerpt:
            covered.append(
                {
                    "description": (
                        "pyproject declares pytest / coverage tooling — Dimension 8 "
                        "engineering excellence quality-gate signal"
                    ),
                    "framework_refs": [REF_DIM_08, REF_PHASE_03],
                    "local_evidence_paths": pyproject_paths,
                }
            )

    if packaging_paths:
        covered.append(
            {
                "description": (
                    "Runtime packaging files present (Dockerfile and/or Compose) — "
                    "deploy/run path documented in-repo (not a Dimension 12 maturity claim)"
                ),
                "framework_refs": [REF_PHASE_01],
                "local_evidence_paths": packaging_paths,
            }
        )

    # --- Gaps ---
    if not has_readme:
        gaps.append(
            {
                "description": (
                    "No README in allowlisted root files — Phase 1 current-state "
                    "lacks an obvious product/purpose narrative for humans and agents"
                ),
                "framework_refs": [REF_PHASE_01, REF_TPL],
                "severity": "medium",
            }
        )

    if pkg is not None:
        scripts = pkg.get("scripts") or {}
        test_keys = [k for k in scripts if re.search(r"^test", k) or "vitest" in k or "jest" in k]
        if not test_keys:
            gaps.append(
                {
                    "description": (
                        "No test script visible in package.json — engineering standards "
                        "(testing) for Phase 3 / Dimension 8 are not evidenced at repo root"
                    ),
                    "framework_refs": [REF_PHASE_03, REF_DIM_08],
                    "severity": "high",
                }
            )
        if "lint" not in scripts and "lint:fix" not in scripts:
            gaps.append(
                {
                    "description": (
                        "No lint script in package.json — Dimension 8 engineering excellence "
                        "quality gate not evidenced"
                    ),
                    "framework_refs": [REF_DIM_08, REF_PHASE_03],
                    "severity": "medium",
                }
            )

    # 009 US1: missing Dockerfile/compose MUST NOT become a Dimension 12 gap.

    # Business alignment: product purpose only weakly evidenced without README body analysis
    if pkg is not None and (pkg.get("private") is True) and not has_readme:
        gaps.append(
            {
                "description": (
                    "Private package without README — Dimension 9 business alignment / "
                    "product intent not documented for stakeholders"
                ),
                "framework_refs": [REF_DIM_09, REF_PHASE_01],
                "severity": "medium",
            }
        )

    if not gaps and local_evidence:
        gaps.append(
            {
                "description": (
                    "Thin allowlist scan found no sharp tooling gaps — still complete a "
                    "Phase 1 current-state assessment (owners, environments, SLOs) beyond root files"
                ),
                "framework_refs": [REF_PHASE_01, REF_TPL],
                "severity": "medium",
            }
        )

    if gaps:
        recommendations.append(
            {
                "text": (
                    "Close the highest-severity local gaps first, then fill Phase 1 "
                    "current-state template fields (owner, environments, constraints) with team input"
                ),
                "kind": "framework_recommendation",
                "framework_refs": [REF_PHASE_01, REF_TPL],
            }
        )
        if any(REF_DIM_08 in g.get("framework_refs", []) for g in gaps):
            recommendations.append(
                {
                    "text": (
                        "Add or document test/lint scripts (and CI later) to evidence "
                        "Dimension 8 engineering excellence"
                    ),
                    "kind": "framework_recommendation",
                    "framework_refs": [REF_DIM_08, REF_PHASE_03],
                }
            )

    return gaps, covered, recommendations


def _parse_package_json(entry: dict[str, Any] | None) -> dict[str, Any] | None:
    if not entry:
        return None
    excerpt = entry.get("excerpt") or ""
    # excerpts may end with …
    text = excerpt.rstrip("…").rstrip()
    try:
        data = json.loads(text)
        return data if isinstance(data, dict) else None
    except json.JSONDecodeError:
        # truncated JSON — recover name/scripts via light regex
        name_m = re.search(r'"name"\s*:\s*"([^"]+)"', text)
        ver_m = re.search(r'"version"\s*:\s*"([^"]+)"', text)
        scripts: dict[str, str] = {}
        for key in (
            "build",
            "dev",
            "lint",
            "lint:fix",
            "format",
            "format:check",
            "test",
            "test:unit",
            "start",
        ):
            if re.search(rf'"{re.escape(key)}"\s*:', text):
                scripts[key] = "present"
        deps: dict[str, str] = {}
        if '"nuxt"' in text:
            deps["nuxt"] = "present"
        if '"@nuxt/content"' in text:
            deps["@nuxt/content"] = "present"
        out: dict[str, Any] = {"scripts": scripts, "dependencies": deps}
        if name_m:
            out["name"] = name_m.group(1)
        if ver_m:
            out["version"] = ver_m.group(1)
        if '"private"' in text and re.search(r'"private"\s*:\s*true', text):
            out["private"] = True
        return out if out.get("name") or scripts or deps else None

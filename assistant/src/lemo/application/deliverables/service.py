"""DeliverableService — GapAnalysis generate/validate/render (006)."""

from __future__ import annotations

import json
import re
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from lemo.adapters.outputs_fs.store import OutputsFsStore
from lemo.application.capabilities.service import CapabilityService
from lemo.application.repo_evidence.service import RepoEvidenceService
from lemo.application.deliverables.provenance import (
    derive_in_scope_concepts,
    read_framework_version,
)
from lemo.application.repo_evidence.applicability import (
    assess_applicability,
    dim12_or_phase5_out_of_scope,
    reconcile_in_scope_concepts,
)
from lemo.application.repo_evidence.gap_synth import (
    synthesize_from_framework_scope,
    synthesize_from_local_evidence,
)
from lemo.application.repo_evidence.url_detect import (
    detect_remote_repo_url,
    has_usable_repo_path,
)
from lemo.application.retrieval.paths import ASSISTANT_ROOT
from lemo.application.retrieval.search import RetrievalService
from lemo.domain.deliverables.models import E2E_TYPES, Deliverable, ValidationResult
from lemo.domain.deliverables.refuse import (
    REMOTE_REPO_URL_WITHOUT_PATH,
    refuse_payload,
)
from lemo.domain.grounding.policy import GroundingService

GENERATOR_VERSION = "deliverables-v0"
SCHEMA_GAP = "assistant/schemas/deliverables/gap_analysis.schema.json"

_FENCE_RE = re.compile(r"```[\w-]*\n.*?```", re.DOTALL)
_OPEN_FENCE_RE = re.compile(r"```[\w-]*\n.*", re.DOTALL)


_TEMPLATE_PLACEHOLDER_RE = re.compile(r"\{\{[^{}]+\}\}")


def excerpt_for_context(text: str, limit: int = 240) -> str:
    """Plain excerpt for gap bullets — never leak fenced Mermaid/code into Markdown."""
    t = text or ""
    t = _FENCE_RE.sub(" ", t)
    t = _OPEN_FENCE_RE.sub(" ", t)
    # Drop leading markdown headings / list markers so bullets stay one line.
    t = re.sub(r"(?m)^\s{0,3}#{1,6}\s+", "", t)
    t = re.sub(r"(?m)^\s*[-*]\s+", "", t)
    # Templates ship {{org}}, {{name}}, {{YYYY-MM-DD}} — never show raw Mustache.
    t = _TEMPLATE_PLACEHOLDER_RE.sub("", t)
    # Drop labels that only pointed at removed placeholders (Owner:/Date:…).
    t = re.sub(r"\*\*[^*]+:\*\*\s*", "", t)
    t = re.sub(r"(?i)\b(owner|date|org|product area)\s*:\s*", "", t)
    t = re.sub(r"\s+[—–-]\s*(?=\*\*|\bPhase\b|$)", " — ", t)
    t = re.sub(r"\s+", " ", t).strip(" :;—–-")
    if len(t) <= limit:
        return t
    cut = t[: limit - 1]
    if " " in cut:
        cut = cut.rsplit(" ", 1)[0]
    return cut.rstrip(".,;:") + "…"


def _title_from_situation(situation: str, *, limit: int = 72) -> str:
    """Readable Gap analysis title — truncate on a word boundary."""
    sit = re.sub(r"\s+", " ", (situation or "").strip())
    if not sit:
        return "Gap analysis: untitled"
    prefix = "Gap analysis: "
    budget = max(24, limit)
    if len(sit) <= budget:
        return prefix + sit
    cut = sit[:budget]
    if " " in cut:
        cut = cut.rsplit(" ", 1)[0]
    return prefix + cut.rstrip(".,;:") + "…"

_MARKET_MARKERS = (
    "market",
    "markets",
    "competitor",
    "competitive",
    "today's market",
    "todays market",
    "go-to-market",
    "gtm",
    "market share",
    "market trend",
)


def _situation_is_market_heavy(situation: str) -> bool:
    """True when the user asks for market/competitor analysis — not when they disclaim it."""
    low = situation.lower()
    # Strip explicit abstain / disclaimer phrases so "No market or competitor claims"
    # does not trigger the market-heavy path.
    scrubbed = re.sub(
        r"\bno\s+(?:market|markets|competitor|competitive|gtm)\b[^.;\n]*",
        " ",
        low,
    )
    scrubbed = re.sub(
        r"\bwithout\s+(?:market|markets|competitor|competitive)\b[^.;\n]*",
        " ",
        scrubbed,
    )
    scrubbed = re.sub(
        r"\b(?:abstain|avoid)\s+from\s+(?:market|competitor)[^.;\n]*",
        " ",
        scrubbed,
    )
    return any(m in scrubbed for m in _MARKET_MARKERS)


class DeliverableService:
    def __init__(
        self,
        *,
        capabilities: CapabilityService | None = None,
        retrieval: RetrievalService | None = None,
        grounding: GroundingService | None = None,
        outputs: OutputsFsStore | None = None,
        schema_dir: Path | None = None,
        repo_evidence: RepoEvidenceService | None = None,
    ) -> None:
        self.capabilities = capabilities or CapabilityService()
        self.retrieval = retrieval
        self.grounding = grounding
        self.outputs = outputs or OutputsFsStore()
        self.schema_dir = schema_dir or (ASSISTANT_ROOT / "schemas" / "deliverables")
        self.repo_evidence = repo_evidence or RepoEvidenceService()

    def generate(
        self,
        *,
        type: str,
        situation: str,
        options: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        options = options or {}
        if type not in E2E_TYPES:
            return {
                "code": "unsupported_type",
                "type": type,
                "message": f"Deliverable type not E2E in v1: {type}",
            }
        if not self.capabilities.type_allowed(type):
            return {
                "code": "unsupported_type",
                "type": type,
                "message": f"Type not enabled in curated matrix: {type}",
            }
        if type == "gap_analysis":
            detected = detect_remote_repo_url(situation, options)
            if detected and not has_usable_repo_path(options):
                return refuse_payload(
                    code=REMOTE_REPO_URL_WITHOUT_PATH,
                    type=type,
                    detected_url=detected,
                )
            return self._generate_gap_analysis(situation, options)
        return {"code": "unsupported_type", "type": type, "message": "Unknown type"}

    def _generate_gap_analysis(
        self, situation: str, options: dict[str, Any]
    ) -> dict[str, Any]:
        local_evidence: list[dict[str, Any]] = []
        resolved_repo: str | None = None
        if has_usable_repo_path(options):
            bundle, refuse = self.repo_evidence.collect(str(options["repo_path"]).strip())
            if refuse is not None:
                return refuse
            assert bundle is not None
            resolved_repo = bundle.repo_path
            local_evidence = [e.to_dict() for e in bundle.evidence]

        hits: list[Any] = []
        if self.retrieval is not None and situation.strip():
            try:
                hits = self.retrieval.search(situation, top_k=int(options.get("top_k", 8)))
            except Exception:  # noqa: BLE001
                hits = []

        sources = [
            {
                "path": h.path,
                "heading_path": list(getattr(h, "heading_path", None) or []),
                "chunk_id": getattr(h, "chunk_id", None),
                "manifest_id": getattr(h, "manifest_id", None),
            }
            for h in hits
        ]
        market_heavy = _situation_is_market_heavy(situation)
        local_gaps: list[dict[str, Any]] = []
        local_covered: list[dict[str, Any]] = []
        local_recs: list[dict[str, Any]] = []
        if local_evidence:
            local_gaps, local_covered, local_recs = synthesize_from_local_evidence(
                local_evidence
            )

        applicability = assess_applicability(situation, local_evidence)
        if dim12_or_phase5_out_of_scope(applicability):
            # Suppress any residual packaging/Dim12 noise (009 US5)
            local_gaps = [
                g
                for g in local_gaps
                if not (
                    (
                        "docker" in (g.get("description") or "").lower()
                        or "compose" in (g.get("description") or "").lower()
                    )
                    and any(
                        "12-technical" in r or "dimensions/12" in r
                        for r in (g.get("framework_refs") or [])
                    )
                )
            ]

        # 009 US2: covered = repo-backed only; retrieval → framework_context
        # Prefer Phase / Dimension hits over templates / miscellaneous.
        covered = list(local_covered)

        def _fw_rank(h: Any) -> int:
            p = (getattr(h, "path", "") or "").replace("\\", "/").lower()
            if "/phases/" in p:
                return 0
            if "/dimensions/" in p:
                return 1
            if "maturity-scorecard" in p:
                return 2
            if p.startswith("templates/"):
                return 3
            return 4

        framework_context: list[dict[str, Any]] = []
        for h in sorted(hits, key=_fw_rank):
            path = getattr(h, "path", "") or ""
            if "glossary" in path:
                continue
            framework_context.append(
                {
                    "description": excerpt_for_context(h.text or ""),
                    "framework_refs": [path],
                }
            )
            if len(framework_context) >= 5:
                break

        gaps: list[dict[str, Any]] = list(local_gaps)
        # Scope for framework synthesis (pre-reconcile is fine for Phase/Dim hints)
        if options.get("in_scope_concepts"):
            early_scope = list(options.get("in_scope_concepts") or [])
        else:
            early_scope = derive_in_scope_concepts(situation, hits)

        if not gaps and hits and not local_evidence:
            fw_gaps, fw_recs = synthesize_from_framework_scope(
                situation, hits, in_scope=early_scope
            )
            gaps.extend(fw_gaps)
            local_recs = list(local_recs) + list(fw_recs)

        if not gaps and not hits:
            if market_heavy:
                gaps.append(
                    {
                        "description": (
                            "Market / competitive claims are outside retrieved framework "
                            "coverage — abstain from invented market research"
                        ),
                        "framework_refs": [],
                        "severity": "high",
                    }
                )
            else:
                gaps.append(
                    {
                        "description": "No framework passages retrieved for this situation",
                        "framework_refs": [],
                        "severity": "high",
                    }
                )

        recommendations: list[dict[str, Any]] = list(local_recs)
        if hits and not recommendations:
            recommendations.append(
                {
                    "text": (
                        "Use retrieved Phase / Dimension passages as a checklist; "
                        "bind a repo path before claiming Covered (repo) items"
                    ),
                    "kind": "framework_recommendation",
                    "framework_refs": [hits[0].path],
                }
            )
        # Only add market abstain when the situation actually asks for market claims
        if market_heavy:
            recommendations.append(
                {
                    "text": (
                        "Abstain from market-size, competitor, or trend claims not "
                        "supported by framework sources; use Dimension 9 / Phase docs only when cited"
                    ),
                    "kind": "synthesis",
                    "framework_refs": [hits[0].path] if hits else [],
                }
            )
        elif not recommendations and not hits:
            recommendations.append(
                {
                    "text": "Abstain from invented gaps — refine the situation or ingest index",
                    "kind": "synthesis",
                    "framework_refs": [],
                }
            )

        now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        fw_version, fw_ver_note = read_framework_version(
            override=options.get("framework_version")
        )
        if options.get("in_scope_concepts"):
            in_scope = list(options.get("in_scope_concepts") or [])
        else:
            in_scope = derive_in_scope_concepts(situation, hits)
        in_scope = reconcile_in_scope_concepts(in_scope, applicability)
        body: dict[str, Any] = {
            "situation": situation.strip(),
            "in_scope_concepts": in_scope,
            "gaps": gaps,
            "covered": covered,
            "framework_context": framework_context,
            "recommendations": recommendations,
            "applicability": applicability,
        }
        if resolved_repo is not None:
            body["repo_path"] = resolved_repo
            body["local_evidence"] = local_evidence

        deliverable = Deliverable(
            id=str(uuid.uuid4()),
            type="gap_analysis",
            title=_title_from_situation(situation),
            created_at=now,
            framework_version=fw_version,
            sensitivity=str(options.get("sensitivity") or "internal"),
            generator_version=GENERATOR_VERSION,
            sources=sources,
            body=body,
            claims_kind_summary={
                "synthesis": sum(
                    1 for r in recommendations if r["kind"] == "synthesis"
                ),
                "framework_recommendation": sum(
                    1 for r in recommendations if r["kind"] == "framework_recommendation"
                ),
            },
        )
        if deliverable.sensitivity not in ("public", "internal", "confidential"):
            deliverable.sensitivity = "internal"

        structural = self.validate(json_obj=deliverable.to_dict())
        grounding_notes: list[str] = []
        if fw_ver_note:
            grounding_notes.append(fw_ver_note)
        sit_l = situation.lower()
        if (
            not in_scope
            and hits
            and ("phase" in sit_l or "dimension" in sit_l)
        ):
            grounding_notes.append("in_scope_concepts_empty_after_phase_dim_ask")
        grounding_ok = True
        if self.grounding is not None and situation.strip():
            try:
                gr = self.grounding.ground(situation)
                grounding_ok = gr.status != "abstain" or bool(hits)
                grounding_notes.append(f"grounding_status={gr.status}")
            except Exception as exc:  # noqa: BLE001
                grounding_ok = False
                grounding_notes.append(f"grounding_error={exc}")
        elif not hits:
            grounding_ok = False
            grounding_notes.append("no_retrieval_hits")

        markdown = self._render_gap_md(deliverable)
        write = bool(options.get("write", True))
        paths: dict[str, str] = {}
        if write and structural.ok:
            try:
                paths = self.outputs.write_deliverable(
                    deliverable, markdown=markdown, schema_id=SCHEMA_GAP
                )
            except PermissionError as exc:
                return {
                    "code": "export_path_forbidden",
                    "message": str(exc),
                    "deliverable": deliverable.to_dict(),
                }

        return {
            "deliverable": deliverable.to_dict(),
            "paths": paths,
            "validation": structural.to_dict(),
            "grounding_ok": grounding_ok,
            "grounding_notes": grounding_notes,
        }

    def validate(
        self,
        *,
        path: str | None = None,
        json_obj: dict[str, Any] | None = None,
    ) -> ValidationResult:
        data = json_obj
        if path:
            data = json.loads(Path(path).read_text(encoding="utf-8"))
        if data is None:
            return ValidationResult(
                ok=False, errors=[{"path": "$", "message": "no json provided"}]
            )
        dtype = data.get("type")
        schema_path = self.schema_dir / f"{dtype}.schema.json"
        if dtype == "gap_analysis":
            schema_path = self.schema_dir / "gap_analysis.schema.json"
        if not schema_path.is_file():
            return ValidationResult(
                ok=False,
                errors=[{"path": "type", "message": f"no schema for type={dtype}"}],
            )
        try:
            import jsonschema

            schema = json.loads(schema_path.read_text(encoding="utf-8"))
            jsonschema.validate(instance=data, schema=schema)
        except Exception as exc:  # noqa: BLE001 — surface as schema_invalid
            return ValidationResult(
                ok=False,
                errors=[{"path": "$", "message": str(exc)}],
            )
        notes: list[str] = []
        grounding_ok: bool | None = None
        sources = data.get("sources") or []
        if not sources:
            grounding_ok = False
            notes.append("no sources — structural OK but weakly grounded")
        else:
            grounding_ok = True
        return ValidationResult(
            ok=True, errors=[], grounding_ok=grounding_ok, grounding_notes=notes
        )

    def _render_gap_md(self, d: Deliverable) -> str:
        body = d.body
        covered = body.get("covered") or []
        framework_context = body.get("framework_context") or []
        applicability = body.get("applicability") or []
        gaps = body.get("gaps") or []
        recommendations = body.get("recommendations") or []

        lines = [
            f"# {d.title}",
            "",
            f"- id: `{d.id}`",
            f"- type: `{d.type}`",
            f"- sensitivity: `{d.sensitivity}`",
            f"- created: `{d.created_at}`",
            "",
            "## Situation",
            body.get("situation") or "_(none)_",
        ]

        lines.append("")
        lines.append("## Covered (repo)")
        if covered:
            for item in covered:
                refs = ", ".join(item.get("framework_refs") or [])
                lep = item.get("local_evidence_paths") or []
                lep_s = f" _(evidence: {', '.join(lep)})_" if lep else ""
                lines.append(f"- {item.get('description')} _(refs: {refs})_{lep_s}")
        else:
            lines.append("_No local repo evidence bound yet._")

        lines.append("")
        lines.append("## Framework context")
        if framework_context:
            for item in framework_context:
                refs = ", ".join(item.get("framework_refs") or [])
                lines.append(f"- {item.get('description')} _(refs: {refs})_")
        else:
            lines.append("_No framework passages retrieved._")

        if applicability:
            lines.append("")
            lines.append("## Applicability")
            for item in applicability:
                refs = ", ".join(item.get("framework_refs") or [])
                ref_s = f" _(refs: {refs})_" if refs else ""
                lines.append(
                    f"- **{item.get('scope')}** — `{item.get('status')}`: "
                    f"{item.get('reason')}{ref_s}"
                )

        lines.append("")
        lines.append("## Gaps")
        if gaps:
            for item in gaps:
                refs = ", ".join(item.get("framework_refs") or [])
                lines.append(f"- {item.get('description')} _(refs: {refs})_")
        else:
            lines.append(
                "_No gaps yet — bind a repo path for product evidence, or name a "
                "Phase / Dimension so assessment checklist gaps can be synthesized._"
            )

        lines.append("")
        lines.append("## Recommendations")
        if recommendations:
            for item in recommendations:
                lines.append(
                    f"- **{item.get('kind')}**: {item.get('text')} "
                    f"(refs: {', '.join(item.get('framework_refs') or [])})"
                )
        else:
            lines.append("_None yet._")

        lines.extend(
            [
                "",
                "```mermaid",
                "flowchart LR",
                "  S[Situation] --> C[Covered]",
                "  S --> G[Gaps]",
                "  C --> R[Recommendations]",
                "  G --> R",
                "```",
                "",
            ]
        )
        return "\n".join(lines) + "\n"

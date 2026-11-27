"""Live MCP tool registry + capability catalogue markdown (implemented only)."""

from __future__ import annotations

from dataclasses import dataclass

from lemo.application.health import CLOUD_DISCLOSURE, IMPLEMENTED_TOOLS


@dataclass(frozen=True)
class ToolSpec:
    name: str
    description: str


# Live registry — single source of truth for implemented tools.
TOOL_REGISTRY: tuple[ToolSpec, ...] = (
    ToolSpec("health", "Return HealthReport (always callable)."),
    ToolSpec(
        "search_framework",
        "Hybrid search over framework index via RetrievalPort.",
    ),
    ToolSpec(
        "explain_topic",
        "Grounded explain; may abstain/partial/covered per Phase 2 policy.",
    ),
    ToolSpec(
        "catalogue_browse",
        "Browse rebuilt CatalogueConcept entries (optional type/manifest_kind filters).",
    ),
    ToolSpec(
        "catalogue_get_related",
        "Related concepts with explicit/inferred provenance labelling.",
    ),
    ToolSpec(
        "skills_discover",
        "Rank curated skills for a situation (framework_refs required; never fabricate).",
    ),
    ToolSpec(
        "capability_list",
        "List enabled capabilities from curated matrix (never auto-enable).",
    ),
    ToolSpec(
        "generate_deliverable",
        "Generate deliverable by type (v1: gap_analysis only); refuse unsupported.",
    ),
    ToolSpec(
        "validate_deliverable",
        "Validate deliverable JSON/path against schema (+ grounding notes).",
    ),
    ToolSpec(
        "diagnostics",
        "DiagnosticReport: health + pinned tag + content-hash local mods (scrubbed).",
    ),
)


def registry_names() -> frozenset[str]:
    return frozenset(t.name for t in TOOL_REGISTRY)


def assert_registry_matches_implemented() -> None:
    live = registry_names()
    expected = frozenset(IMPLEMENTED_TOOLS)
    if live != expected:
        raise AssertionError(
            f"TOOL_REGISTRY {sorted(live)} != IMPLEMENTED_TOOLS {sorted(expected)}"
        )


def catalogue_markdown(*, names: frozenset[str] | None = None) -> str:
    """Human + resource body: only tools in the live (or provided) registry."""
    assert_registry_matches_implemented()
    specs = TOOL_REGISTRY
    if names is not None:
        specs = tuple(t for t in TOOL_REGISTRY if t.name in names)
    lines = [
        "# Lemo MCP capability catalogue (live)",
        "",
        "## Cloud disclosure",
        "",
        CLOUD_DISCLOSURE,
        "",
        "## Implemented tools",
        "",
    ]
    for t in specs:
        lines.append(f"- `{t.name}` — {t.description}")
    lines.extend(
        [
            "",
            "## Policy",
            "",
            "- Catalogue lists **implemented** tools only (no aspirational entries).",
            "- Drift between this catalogue and the live registry fails CI and health `catalogue_match`.",
            "- Do not invent framework content outside retrieved evidence.",
            "",
        ]
    )
    return "\n".join(lines)


def catalogue_match(doc_names: frozenset[str] | None = None) -> tuple[bool, str]:
    """Compare live registry to doc/catalogue name set (default: self)."""
    live = registry_names()
    doc = doc_names if doc_names is not None else live
    ok = live == doc
    detail = f"live={','.join(sorted(live))} doc={','.join(sorted(doc))}"
    return ok, detail

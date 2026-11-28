"""Compile curated skills.json → Anthropic-shaped SKILL folders (012 / AWP 12.4)."""

from __future__ import annotations

import argparse
import re
from dataclasses import dataclass
from pathlib import Path

from lemo.application.skills.service import SkillsService
from lemo.application.skills.ship_set import DOMAIN_SHIP_SET_IDS
from lemo.domain.catalogue.models import SkillEntry

_DEFAULT_ROOT = Path(__file__).resolve().parents[4] / "data" / "catalogue" / "skills"


@dataclass
class DriftReport:
    ok: bool
    mismatched: list[str]
    code: str | None = None

    def to_dict(self) -> dict:
        return {"ok": self.ok, "mismatched": self.mismatched, "code": self.code}


def _skill_md(entry: SkillEntry) -> str:
    recovery_lines: list[str] = []
    if isinstance(entry.recovery, list):
        for row in entry.recovery:
            recovery_lines.append(
                f"- **{row.get('failure', '')}** → {row.get('fix', '')}"
            )
    elif entry.recovery:
        recovery_lines.append(str(entry.recovery))

    steps = "\n".join(f"{i}. {s}" for i, s in enumerate(entry.steps, 1))
    return f"""# {entry.title}

**id:** `{entry.id}`  
**Purpose:** {entry.purpose}

## User Spec slice

{entry.implements_user_spec_slice or "(unset)"}

## When to use

{chr(10).join(f"- {s}" for s in entry.situations)}

## Steps

{steps}

## Success

- **Outcome:** {entry.success_outcome or ""}
- **Trajectory:** {entry.success_trajectory or ""}

## Recovery

{chr(10).join(recovery_lines) if recovery_lines else "- (none)"}

## Tools

- **Required:** {", ".join(entry.required_tools) or "(none — offline-valid)"}
- **Optional:** {", ".join(entry.optional_tools) or "(none)"}
- **Forbidden:** {", ".join(entry.forbidden_tools) or "(none)"}

## Framework refs

{chr(10).join(f"- `{r.get('path') or r.get('manifest_id')}`" for r in entry.framework_refs)}

_Compiled from curated `skills.json`. Do not invent framework doctrine._
"""


def _tool_policy_md(entry: SkillEntry) -> str:
    return f"""# Tool policy — {entry.id}

| Kind | Tools |
|------|-------|
| required | {", ".join(f"`{t}`" for t in entry.required_tools) or "_(empty — offline-valid)_"} |
| optional | {", ".join(f"`{t}`" for t in entry.optional_tools) or "_(none)_"} |
| forbidden | {", ".join(f"`{t}`" for t in entry.forbidden_tools) or "_(none)_"} |
"""


def _framework_refs_md(entry: SkillEntry) -> str:
    lines = [f"# Framework refs — {entry.id}", ""]
    for ref in entry.framework_refs:
        path = ref.get("path") or ""
        mid = ref.get("manifest_id") or ""
        lines.append(f"- path=`{path}` manifest_id=`{mid}`")
    lines.append("")
    lines.append("Pointers only — framework Markdown remains SoT under `framework/`.")
    return "\n".join(lines) + "\n"


def _run_modes_md(entry: SkillEntry) -> str:
    return f"""# Run modes — {entry.id}

1. **MCP** — `skills_discover` → follow steps → call optional tools when available.
2. **No-tools** — follow steps + framework refs as a checklist (required_tools empty ⇒ valid).
3. **Symbiosis** — skill owns procedure/eval; MCP owns grounded retrieval + validated outputs.

Required tools for this skill: {entry.required_tools or "[]"}.
"""


def export_skill(
    entry: SkillEntry,
    *,
    root: Path | None = None,
) -> Path:
    base = root or _DEFAULT_ROOT
    out = base / entry.id
    out.mkdir(parents=True, exist_ok=True)
    (out / "SKILL.md").write_text(_skill_md(entry), encoding="utf-8")
    ref = out / "reference"
    ref.mkdir(exist_ok=True)
    (ref / "tool-policy.md").write_text(_tool_policy_md(entry), encoding="utf-8")
    (ref / "framework-refs.md").write_text(_framework_refs_md(entry), encoding="utf-8")
    (ref / "run-modes.md").write_text(_run_modes_md(entry), encoding="utf-8")
    return out


def export_ship_set(
    *,
    root: Path | None = None,
    service: SkillsService | None = None,
) -> list[Path]:
    svc = service or SkillsService()
    by_id = {s.id: s for s in svc.list()}
    paths: list[Path] = []
    for sid in DOMAIN_SHIP_SET_IDS:
        entry = by_id.get(sid)
        if entry is None:
            raise KeyError(f"ship-set skill missing from catalogue: {sid}")
        paths.append(export_skill(entry, root=root))
    readme = (root or _DEFAULT_ROOT) / "README.md"
    readme.parent.mkdir(parents=True, exist_ok=True)
    readme.write_text(
        "# Compiled skill exports\n\n"
        "Generated from curated `skills.json` — do not hand-edit as SoT.\n"
        "Regenerate: `python -m lemo.application.skills.export`\n",
        encoding="utf-8",
    )
    return paths


def check_drift(
    *,
    root: Path | None = None,
    service: SkillsService | None = None,
) -> DriftReport:
    svc = service or SkillsService()
    by_id = {s.id: s for s in svc.list()}
    base = root or _DEFAULT_ROOT
    mismatched: list[str] = []
    for sid in DOMAIN_SHIP_SET_IDS:
        entry = by_id.get(sid)
        if entry is None:
            mismatched.append(sid)
            continue
        skill_md = base / sid / "SKILL.md"
        if not skill_md.is_file():
            mismatched.append(sid)
            continue
        text = skill_md.read_text(encoding="utf-8")
        if entry.purpose not in text:
            mismatched.append(sid)
            continue
        if entry.implements_user_spec_slice and entry.implements_user_spec_slice not in text:
            mismatched.append(sid)
    if mismatched:
        return DriftReport(ok=False, mismatched=mismatched, code="export_drift")
    return DriftReport(ok=True, mismatched=[], code=None)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Export Domain ship-set skills to SKILL folders")
    parser.add_argument(
        "--root",
        type=Path,
        default=_DEFAULT_ROOT,
        help="Output root (default: assistant/data/catalogue/skills)",
    )
    parser.add_argument("--check", action="store_true", help="Drift check only")
    args = parser.parse_args(argv)
    if args.check:
        report = check_drift(root=args.root)
        print(report.to_dict())
        return 0 if report.ok else 1
    paths = export_ship_set(root=args.root)
    print(f"exported {len(paths)} skills → {args.root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

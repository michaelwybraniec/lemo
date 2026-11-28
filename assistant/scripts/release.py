#!/usr/bin/env python3
"""One-command assistant release (Keep a Changelog + semver + git tag).

Best practice for this monorepo:
  - Assistant (MCP) uses SemVer in pyproject.toml → GitHub tag vX.Y.Z
  - Framework docs use MANIFEST.json version (separate; optional --framework)
  - CHANGELOG.md: move ## Unreleased bullets under a dated release heading
  - Consumer channel = GitHub release tags (ADR-0006)

Examples:
  python assistant/scripts/release.py --bump minor --dry-run
  python assistant/scripts/release.py --version 0.3.0
  python assistant/scripts/release.py --bump minor --push
  python assistant/scripts/release.py --version 0.3.0 --framework 2.1 --push
"""

from __future__ import annotations

import argparse
import datetime as dt
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # monorepo root
ASSISTANT = ROOT / "assistant"
PYPROJECT = ASSISTANT / "pyproject.toml"
CHANGELOG = ROOT / "CHANGELOG.md"
MANIFEST = ROOT / "framework" / "MANIFEST.json"


def run(cmd: list[str], *, check: bool = True) -> subprocess.CompletedProcess[str]:
    print("+", " ".join(cmd))
    return subprocess.run(cmd, cwd=ROOT, text=True, check=check, capture_output=False)


def git_ok(*args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()


def read_pyproject_version() -> str:
    text = PYPROJECT.read_text(encoding="utf-8")
    m = re.search(r'^version\s*=\s*"([^"]+)"', text, re.M)
    if not m:
        raise SystemExit("version not found in pyproject.toml")
    return m.group(1)


def write_pyproject_version(version: str) -> None:
    text = PYPROJECT.read_text(encoding="utf-8")
    text2, n = re.subn(
        r'^version\s*=\s*"[^"]+"', f'version = "{version}"', text, count=1, flags=re.M
    )
    if n != 1:
        raise SystemExit("failed to bump pyproject.toml version")
    PYPROJECT.write_text(text2, encoding="utf-8")


def bump_semver(current: str, part: str) -> str:
    major, minor, patch = (int(x) for x in current.split("."))
    if part == "major":
        return f"{major + 1}.0.0"
    if part == "minor":
        return f"{major}.{minor + 1}.0"
    if part == "patch":
        return f"{major}.{minor}.{patch + 1}"
    raise SystemExit(f"unknown bump part: {part}")


def cut_changelog(version: str, *, framework_note: str | None) -> None:
    text = CHANGELOG.read_text(encoding="utf-8")
    if "## Unreleased" not in text:
        raise SystemExit("CHANGELOG.md missing ## Unreleased")
    today = dt.date.today().isoformat()
    title = f"## Assistant {version} — {today}"
    if framework_note:
        title += f" (framework {framework_note})"

    # Split Unreleased body from the rest
    pre, rest = text.split("## Unreleased", 1)
    # rest starts with optional blank line then bullets until next ##
    m = re.match(r"\n?(.*?)(\n## |\Z)", rest, flags=re.S)
    if not m:
        raise SystemExit("could not parse Unreleased section")
    body = m.group(1).strip("\n")
    after = rest[m.end(1) :]  # begins with \n## or empty
    if after.startswith("\n## "):
        after = after[1:]  # drop leading newline so ## stays at line start via join
    bullets = [ln for ln in body.splitlines() if ln.strip()]
    if not bullets:
        raise SystemExit("## Unreleased has no bullets — nothing to release")

    new_unreleased = "## Unreleased\n\n"
    released = title + "\n\n" + "\n".join(bullets) + "\n\n"
    # Ensure after starts with ##
    if after and not after.startswith("##"):
        after = after.lstrip("\n")
    out = pre.rstrip() + "\n\n" + new_unreleased + released + after.lstrip("\n")
    if not out.endswith("\n"):
        out += "\n"
    CHANGELOG.write_text(out, encoding="utf-8")


def maybe_bump_framework(version: str | None) -> str | None:
    if not version:
        return None
    text = MANIFEST.read_text(encoding="utf-8")
    text2, n = re.subn(
        r'"version"\s*:\s*"[^"]+"', f'"version": "{version}"', text, count=1
    )
    if n != 1:
        raise SystemExit("failed to bump framework/MANIFEST.json version")
    MANIFEST.write_text(text2, encoding="utf-8")
    return version


def ensure_changelog_intro() -> None:
    """Ensure intro mentions assistant vs framework version tracks."""
    text = CHANGELOG.read_text(encoding="utf-8")
    needle = "Assistant releases use headings like `## Assistant X.Y.Z`"
    if needle in text:
        return
    old = (
        "Framework versions below track the Markdown under `framework/` and monorepo docs "
        "that describe it.  \n"
        "Assistant/runtime changes that matter to operators are listed under the same headings "
        "when they ship with a framework cut; deep product history lives in Speckit/AWP under "
        "`assistant/`.\n"
    )
    new = (
        "Two version tracks:\n"
        "- **Framework** — `framework/MANIFEST.json` (headings like `## 2.1 — …`).\n"
        "- **Assistant (MCP)** — `assistant/pyproject.toml` (headings like "
        "`## Assistant X.Y.Z — YYYY-MM-DD`).\n\n"
        "Ship with: `python assistant/scripts/release.py --bump minor` "
        "(add `--push` to publish tag + GitHub Release).\n"
        "Deep product history lives in Speckit/AWP under `assistant/`.\n"
    )
    if old in text:
        CHANGELOG.write_text(text.replace(old, new, 1), encoding="utf-8")
    elif "Two version tracks" not in text:
        # insert after title
        CHANGELOG.write_text(
            text.replace("# Changelog\n\n", "# Changelog\n\n" + new + "\n", 1),
            encoding="utf-8",
        )


def main() -> int:
    ap = argparse.ArgumentParser(description="Release Lemo assistant (semver + changelog + tag)")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--version", help="Explicit semver, e.g. 0.3.0")
    g.add_argument("--bump", choices=("major", "minor", "patch"), help="Bump from current")
    ap.add_argument("--framework", help="Optional framework MANIFEST version bump (e.g. 2.2)")
    ap.add_argument("--dry-run", action="store_true", help="Print plan; do not write/commit/tag")
    ap.add_argument("--push", action="store_true", help="git push + tag + gh release create")
    ap.add_argument("--skip-tests", action="store_true", help="Skip pytest before release")
    ap.add_argument(
        "--allow-dirty",
        action="store_true",
        help="Allow unrelated dirty files (still stages only release paths)",
    )
    args = ap.parse_args()

    current = read_pyproject_version()
    new = args.version or bump_semver(current, args.bump)
    tag = f"v{new}"
    print(f"Current assistant version: {current} → {new} (tag {tag})")

    status = git_ok("status", "--porcelain")
    if status and not args.allow_dirty and not args.dry_run:
        print("Working tree dirty. Commit/stash first, or pass --allow-dirty.\n" + status)
        return 2

    if not args.skip_tests and not args.dry_run:
        print("+ pytest (cwd=assistant)")
        subprocess.run(
            [
                str(ASSISTANT / ".venv" / "bin" / "python"),
                "-m",
                "pytest",
                "-q",
                "--tb=line",
            ],
            cwd=ASSISTANT,
            check=True,
        )

    if args.dry_run:
        print("Dry run only — would:")
        print(f"  - bump {PYPROJECT.relative_to(ROOT)} to {new}")
        if args.framework:
            print(f"  - bump MANIFEST to {args.framework}")
        print(f"  - cut CHANGELOG Unreleased → Assistant {new}")
        print(f"  - commit + tag {tag}")
        if args.push:
            print("  - push + gh release create")
        return 0

    ensure_changelog_intro()
    write_pyproject_version(new)
    fw = maybe_bump_framework(args.framework)
    cut_changelog(new, framework_note=fw)

    paths = [
        str(PYPROJECT.relative_to(ROOT)),
        str(CHANGELOG.relative_to(ROOT)),
        str((ASSISTANT / "src/lemo/application/health.py").relative_to(ROOT)),
    ]
    if fw:
        paths.append(str(MANIFEST.relative_to(ROOT)))
    run(["git", "add", *paths])
    msg = f"chore(release): assistant {new}"
    run(["git", "commit", "-m", msg])
    run(["git", "tag", "-a", tag, "-m", f"Lemo assistant {new}"])

    if args.push:
        run(["git", "push", "origin", "HEAD"])
        run(["git", "push", "origin", tag])
        notes = f"Assistant release {new}. See CHANGELOG.md."
        run(
            [
                "gh",
                "release",
                "create",
                tag,
                "--title",
                f"Assistant {new}",
                "--notes",
                notes,
            ]
        )

    print(f"Released {tag}. Next: install pins this tag (ADR-0006).")
    return 0


if __name__ == "__main__":
    sys.exit(main())

# Contributing to Lemo

Contributions are welcome. By opening a pull request you agree that your contribution is licensed under the **Apache License 2.0** (same as the rest of `assistant/` — see [`LICENSE`](./LICENSE) and Apache §5).

## Scope

| In scope | Out of scope |
|----------|----------------|
| Code, tests, docs, schemas under `assistant/` | Writing to `framework/` or `presentation/` |
| Speckit defines / AWP cards that ship Lemo | Inventing framework content or “closing” open questions without evidence |

`framework/` is **read-only**. PRs that modify it (or `presentation/`) will be rejected unless maintainers explicitly request a framework change in a separate track.

## GitHub flow

1. **Issue first** (preferred) — open or claim an issue describing the change; link design OQs / Speckit feature if relevant.
2. **Fork** the repo (or use a branch if you have write access).
3. **Branch** from `main`: `feat/…`, `fix/…`, or `docs/…`.
4. **Implement** only under `assistant/` unless agreed otherwise.
5. **Verify** locally before push:
   - `pytest` from `assistant/` (eval / coverage gate)
   - no unintended diffs under `framework/` or `presentation/` (`git status`)
6. **Open a PR** against `main`:
   - clear summary + test plan
   - link the issue
   - note Speckit T-ids / AWP card ids if you touched define or ship artifacts
7. **Review** — address feedback; maintainers merge when CI is green and boundaries hold.

Release tags remain the consumer update channel; do not treat arbitrary branches as install pins (see [`docs/install.md`](./docs/install.md) / [`docs/security.md`](./docs/security.md)).

## Design workflow (larger changes)

- **Speckit defines** (spec / plan / tasks) before large behaviour changes.
- **AWP ships** mapped cards — do not dual-run `/speckit-implement` and `awp next` on the same workstream.
- Prefer evidence in `assistant/docs/` and honest updates to `specs/OPEN-QUESTIONS.md` over inventing answers.
- Keep [`docs/architecture/`](./docs/architecture/) aligned when you change a critical system (or add an ADR under `docs/adr/`).


## Releases (assistant)

One command (from monorepo root):

```bash
# preview
python assistant/scripts/release.py --bump minor --dry-run

# cut release locally (changelog + pyproject + annotated tag)
python assistant/scripts/release.py --bump minor

# cut + push + GitHub Release
python assistant/scripts/release.py --bump minor --push
```

- Bumps `assistant/pyproject.toml` (SemVer) and moves `CHANGELOG.md` `## Unreleased` → `## Assistant X.Y.Z — date`.
- Optional: `--framework 2.2` also bumps `framework/MANIFEST.json`.
- Tags `vX.Y.Z` — the consumer update channel (ADR-0006).
- Working tree must be clean unless `--allow-dirty`.

## Questions

Use GitHub Issues. For design intent, start from [`base.md`](./base.md) and [`README.md`](./README.md).

# VERIFICATION: Client workspace depth (011)

**Date**: 2026-11-28 · **Spec**: [spec.md](./spec.md) · **Tasks**: [tasks.md](./tasks.md)  
**Audits**: Partial → P0 harden → **remaining harden** (evidence/orient gates, refuse/generate fidelity, SC-010, Advance scopeState)

## Verdict

**Engineering ship (hardened)** — journey exit criteria include situation/scope/evidence/orient/generate; refuse→review proven; skill passage honest; mega-scope capped on journey+skill propose; Unknowns default-open; Advance uses `state.scopeState`. Human SC-007/003/009 open. SC-001/006 not claimed as human Pass.

## Engineering status

| Story | Status | Evidence |
|-------|--------|----------|
| US1 Artefact-primary | **Met (eng)** | Secondary chrome + packet demoted; Unknowns `open`; agent layout checklist below (not fake 5 humans) |
| US2 Journey gates | **Met (eng)** | Situation/scope/evidence/orient/generate gates; review active→completed; refuse_visible + mid-exit with evidence bind |
| US3 Skill micro-flow | **Met (eng)** | `open_passage` + `passage_open_requested`; ungrounded refuse; mega propose capped |
| US4 Unknowns | **Met (eng)** | Inline Resolve/Dismiss; nonempty notes; default-open panel |
| US5 Keyboard + motion | **Met (eng dry-run)** | Docs + control asserts; **human SC-006 confirmatory still open** |
| US6 Human kits | **Met (kits)** | Brand + usability sheets; **SC-007/003/009 human-open** |

## Agent layout checklist (SC-001 eng proxy — not ≥4/5 humans)

| # | Check | Agent |
|---|-------|-------|
| 1 | First paint hides centre/right until open | Pass |
| 2 | After open, right peers are collapsed `<details>` | Pass |
| 3 | Packet/import demoted secondary | Pass |
| 4 | Centre artefact tabs remain primary plane | Pass |
| 5 | Unknowns reachable without hunting (default open) | Pass |

**Human SC-001 ≥4/5 reviewers:** still **Open**.

## FR scorecard

| FR | Status |
|----|--------|
| FR-001–002 | Met |
| FR-003–006 | Met (eng fixtures incl. evidence/orient/refuse/mid-exit bind) |
| FR-007–008 | Met |
| FR-009–010 | Met |
| FR-011–012 | Met eng / SC-006 human open |
| FR-013–015 | Met (SC-010 journey+skill propose fixtures) |

## Human gates (still open)

| Criterion | Kit | Status |
|-----------|-----|--------|
| SC-007 brand | `docs/brand-sc007-review.md` | **Open** |
| SC-003 citations | `docs/usability-sc003-sc009-kit.md` | **Open** |
| SC-009 evidence binding | same kit | **Open** |
| SC-006 human keyboard | `docs/a11y-client.md` | **Open** (eng dry-run only) |
| SC-001 human layout ≥4/5 | agent checklist above | **Open** |

## Regression

```bash
PYTHONPATH=src python -m pytest tests/http_local/ tests/conversation/ -q --cov-fail-under=0
PYTHONPATH=src python scripts/smoke_client_010.py
```

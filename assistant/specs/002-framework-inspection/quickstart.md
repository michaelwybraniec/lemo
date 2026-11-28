# Quickstart: Framework Inspection (002)

## Goal
Ship Phase 1: `assistant/docs/framework-inspection.md` + required inventory; read-only toward `framework/`; **human accept** before `003`.

## Prerequisites
- Phase 0 complete (AWP Task 1 done)
- Speckit `002` clarify session complete (2026-11-27)
- `.specify/feature.json` → `specs/002-framework-inspection`

## Execute (AWP)
```text
# 2.1 inventory — DONE (T004–T006)
awp next    # 2.2 report skeleton (T007) … through 2.7
```
Do **not** start AWP `3.x` or point `feature.json` at `003` until a human accepts the report (SC-006).

## Artifacts

| Path | Required | From |
|------|----------|------|
| `docs/framework-inventory/tree.json` | **yes** | 2.1 ✓ |
| `docs/framework-inventory/tree.txt` | **yes** | 2.1 ✓ |
| `docs/framework-inventory/manifest-summary.md` | **yes** | 2.1 ✓ |
| `docs/framework-inventory/relationship-samples.md` | **yes** | 2.1 ✓ |
| `docs/framework-inspection.md` | **yes** | 2.2–2.7 |

## Verify
```bash
test -f assistant/docs/framework-inspection.md
test -f assistant/docs/framework-inventory/tree.json
test -f assistant/docs/framework-inventory/tree.txt
test -f assistant/docs/framework-inventory/manifest-summary.md
test -f assistant/docs/framework-inventory/relationship-samples.md
rg -n "mixed|inferred|Attestation|003|005|hybrid" assistant/docs/framework-inspection.md
# Implicit examples must be strict-useful (see spec FR-P1-004)
git status -- framework presentation
```
Mark SC boxes in `checklists/requirements.md` when green. Record **human acceptance** before advancing.

## References
`spec.md` Clarifications · `contracts/inspection-report.md` · `data-model.md` · `tasks.md` map · `base.md` §3 §4 §21 · AWP `2.1`–`2.7`

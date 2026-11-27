# Specification Quality Checklist: Capabilities and Deliverables

**Feature**: [spec.md](../spec.md) · [plan.md](../plan.md) · [tasks.md](../tasks.md)  
**Grade**: Excellent define  
**Ship via**: AWP 6.1–6.4

## Define completeness

- [x] Spec references full `assistant/base.md` (design-source)
- [x] Plan / research / data-model / quickstart / contracts / tasks present
- [x] Traceability to base.md sections / program FRs
- [x] Provisional defaults labelled (where applicable)
- [x] Clarifications session 2026-11-27 recorded (5 answers) in spec.md
- [x] Plan / research / data-model / quickstart / contracts refreshed post-clarify (2026-11-27)
- [x] tasks.md + AWP 6.0–6.4 Speckit↔AWP map aligned post-clarify (2026-11-27)

## Success criteria / ship gates

- [x] SC-001: GapAnalysisReport E2E (clarify lock)
- [x] SC-002: unsupported capability refused
- [x] SC-003: schema validate round-trip; no framework writes
- [x] SC-004: INDEX.json + lemo://outputs/index append-only
- [x] SC-005: OPEN-QUESTIONS 8.x/9.x + ADR-0005
- [x] capability-matrix.md published under assistant/docs/ (+ curated JSON SoT)
- [x] Structural vs grounding checks separated

## Path / authority gates

- [x] No writes under `framework/` or `presentation/`
- [x] Outputs only under `assistant/` (or configured non-framework dirs)
- [x] OPEN-QUESTIONS.md updated when status changes
- [x] Do not invent framework content

## Notes

Mark ship-gate boxes only when evidence exists (report, tests, docs, ADR).
Evidence 2026-11-27: AWP 6.1–6.4 commits; `tests/deliverables/` + `tests/mcp/test_deliverable_tools.py`; ADR-0005; `docs/capability-matrix.md`.

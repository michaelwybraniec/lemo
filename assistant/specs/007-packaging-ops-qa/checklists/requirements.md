# Specification Quality Checklist: Packaging, Security, Diagnostics, QA

**Feature**: [spec.md](../spec.md) · [plan.md](../plan.md) · [tasks.md](../tasks.md)  
**Grade**: Excellent define  
**Ship via**: AWP 7.1–7.5

## Define completeness

- [x] Spec references full `assistant/base.md` (design-source)
- [x] Plan / research / data-model / quickstart / contracts / tasks present
- [x] Traceability to base.md sections / program FRs
- [x] Provisional defaults labelled (where applicable)
- [x] Clarifications session 2026-11-27 recorded (5 answers) in spec.md
- [x] Plan / research / data-model / quickstart / contracts refreshed post-clarify (2026-11-27)
- [x] tasks.md + AWP 7.0–7.5 Speckit↔AWP map aligned post-clarify (2026-11-27)

## Success criteria / ship gates

- [x] SC-001: Docker + native paths documented; OS matrix noted
- [x] SC-002: diagnostics include versions + local-mod
- [x] SC-003: eval suite green incl. abstain negatives
- [x] SC-004: MCP catalogue aligned; no framework/presentation writes
- [x] SC-005: update flow non-destructive by default
- [x] 15.6 local LLM not required + cloud disclosure documented
- [x] OPEN-QUESTIONS 13–18 updated; §20 ticks only with evidence

## Path / authority gates

- [x] No writes under `framework/` or `presentation/`
- [x] Outputs only under `assistant/` (or configured non-framework dirs)
- [x] OPEN-QUESTIONS.md updated when status changes
- [x] Do not invent framework content

## Notes

Mark ship-gate boxes only when evidence exists (report, tests, docs, ADR).
Evidence 2026-11-27: AWP 7.1–7.5; ADR-0006; pytest 77 passed; `docs/install.md` / `security.md`.

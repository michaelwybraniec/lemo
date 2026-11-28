# Specification Quality Checklist: Lemo Full Product (Program)

**Feature**: [spec.md](../spec.md) · [plan.md](../plan.md) · [tasks.md](../tasks.md)  
**Grade**: Excellent define  
**Ship via**: n/a (orchestration)

## Define completeness

- [x] Spec references full `assistant/base.md` (design-source)
- [x] Plan / research / data-model / quickstart / contracts / tasks present
- [x] Traceability to base.md sections / program FRs
- [x] Provisional defaults labelled (where applicable)

## Success criteria / ship gates

- [ ] Program spec preserves full base.md context (no shortening of decided FRs)
- [ ] Clarifications Q1 mixed / Q2 always abstain / Q3 non-Docker recorded
- [ ] Chronology SPECS.md + BASE-COVERAGE + OPEN-QUESTIONS exist
- [ ] feature.json points at first ship feature 002
- [ ] AWP linked (Speckit defines / AWP ships)
- [ ] Constitution gates PASS in plan.md

## Path / authority gates

- [ ] No writes under `framework/` or `presentation/`
- [ ] Outputs only under `assistant/` (or configured non-framework dirs)
- [ ] OPEN-QUESTIONS.md updated when status changes
- [ ] Do not invent framework content

## Notes

Mark ship-gate boxes only when evidence exists (report, tests, docs, ADR).

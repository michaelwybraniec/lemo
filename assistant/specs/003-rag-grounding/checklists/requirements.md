# Specification Quality Checklist: Ingest, RAG, and Grounding

**Feature**: [spec.md](../spec.md) · [plan.md](../plan.md) · [tasks.md](../tasks.md)  
**Grade**: Excellent define  
**Ship via**: AWP 3.1–3.4

## Define completeness

- [x] Spec references full `assistant/base.md` (design-source)
- [x] Plan / research / data-model / quickstart / contracts / tasks present
- [x] Traceability to base.md sections / program FRs
- [x] Provisional defaults labelled (where applicable)
- [x] Clarifications session 2026-11-27 recorded (5 answers) in spec.md
- [x] Plan refreshed post-clarify (index path, RRF, CLI, ADR gate, covered/partial)

## Success criteria / ship gates

- [x] SC-001: eval covered/partial/abstain cases
- [x] SC-002: negative tests — no invented guidance
- [x] SC-003: provenance on retrieval hits
- [x] SC-004: incremental re-ingest by hash (or full rebuild flag)
- [x] SC-005: OPEN-QUESTIONS 5.x/6.x updated
- [x] 5.5–5.6 always abstain enforced (incl. general-advice ask)
- [x] ADR-0001 drafted only after minimum eval fixtures pass

## Path / authority gates

- [x] No writes under `framework/` or `presentation/`
- [x] Outputs only under `assistant/` (or configured non-framework dirs)
- [x] OPEN-QUESTIONS.md updated when status changes
- [x] Do not invent framework content

## Notes

Mark ship-gate boxes only when evidence exists (report, tests, docs, ADR).
Shipped 2026-11-27 via AWP 3.1–3.4; pytest `assistant/tests/evaluation/` green (11).

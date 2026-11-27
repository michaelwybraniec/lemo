# Specification Quality Checklist: Catalogue and Skills

**Feature**: [spec.md](../spec.md) · [plan.md](../plan.md) · [tasks.md](../tasks.md)  
**Grade**: Excellent define  
**Ship via**: AWP 5.1–5.4

## Define completeness

- [x] Spec references full `assistant/base.md` (design-source)
- [x] Plan / research / data-model / quickstart / contracts / tasks present
- [x] Traceability to base.md sections / program FRs
- [x] Provisional defaults labelled (where applicable)
- [x] Clarifications session 2026-11-27 recorded (5 answers) in spec.md
- [x] Post-clarify locks: curated skills; JSON+optional SQLite; MANIFEST/`002` rebuild; type+manifest_kind; Workflow deferred
- [x] Plan / research / data-model / quickstart / contracts refreshed post-clarify (2026-11-27)

## Success criteria / ship gates

- [x] SC-001: browse/related on real seeded inventory — `tests/catalogue/test_browse.py`, `test_related_labels.py`
- [x] SC-002: inferred edges labelled in MCP/docs — related payloads + `skills-catalogue.md` §4.4
- [x] SC-003: skills without framework_refs rejected — `tests/skills/test_validate.py`
- [x] SC-004: skills-catalogue.md + §4.4 v1 published — `assistant/docs/skills-catalogue.md`
- [x] SC-005: OPEN-QUESTIONS 4.x/7.x updated; no framework writes — tracker + RO attest 2026-11-27
- [x] 002 inspection report applied before claiming content complete

## Path / authority gates

- [x] No writes under `framework/` or `presentation/`
- [x] Outputs only under `assistant/` (or configured non-framework dirs)
- [x] OPEN-QUESTIONS.md updated when status changes
- [x] Do not invent framework content

## Notes

Mark ship-gate boxes only when evidence exists (report, tests, docs, ADR).
Ship evidence 2026-11-27: AWP 5.1–5.4; ADR-0004; commits through 5.4.

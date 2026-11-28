# Specification Quality Checklist: Hexagonal Core and MCP

**Feature**: [spec.md](../spec.md) · [plan.md](../plan.md) · [tasks.md](../tasks.md)  
**Grade**: Excellent define  
**Ship via**: AWP 4.1–4.4

## Define completeness

- [x] Spec references full `assistant/base.md` (design-source)
- [x] Plan / research / data-model / quickstart / contracts / tasks present
- [x] Traceability to base.md sections / program FRs
- [x] Provisional defaults labelled (where applicable)
- [x] Clarifications session 2026-11-27 recorded (5 answers) in spec.md
- [x] Plan + tasks refreshed post-clarify (lemo move, split DBs, Inspector, catalogue CI+health)

## Success criteria / ship gates

- [x] SC-001: MCP Inspector stdio smoke required + documented (Desktop optional) — evidence: `docs/mcp-capability-catalogue.md` (Inspector CLI 2.17.0 + SDK ClientSession; `tests/mcp/test_stdio_smoke.py`)
- [x] SC-002: domain-no-MCP import lint/test passes — `tests/architecture/test_domain_imports.py`
- [x] SC-003: health/search/explain per contract; abstain path works — `tests/mcp/test_tools.py` + stdio smoke
- [x] SC-004: capability catalogue matches live tools (CI + health on mismatch) — `tests/mcp/test_catalogue_match.py`
- [x] SC-005: no framework/presentation writes — `git status -- framework presentation` clean of Phase 3 writes
- [x] Cloud disclosure present on health/docs
- [x] OPEN-QUESTIONS 10–12 updated

## Path / authority gates

- [x] No writes under `framework/` or `presentation/`
- [x] Outputs only under `assistant/` (or configured non-framework dirs)
- [x] OPEN-QUESTIONS.md updated when status changes
- [x] Do not invent framework content

## Notes

Mark ship-gate boxes only when evidence exists (report, tests, docs, ADR).
Shipped AWP 4.1–4.4 · 2026-11-27.

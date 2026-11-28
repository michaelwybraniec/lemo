# Implementation Plan: Gap evidence fidelity

**Branch**: `009-gap-evidence-fidelity` | **Date**: 2026-11-28 | **Spec**: [spec.md](./spec.md)

**Canonical design:** [`../../../base.md`](../../../base.md) (`assistant/base.md`)  
**Program:** [`../001-lemo-full-product/`](../001-lemo-full-product/) · **OQ:** [`../OPEN-QUESTIONS.md`](../OPEN-QUESTIONS.md) · **Chronology:** [`../SPECS.md`](../SPECS.md)  
**Execution:** Speckit defines; AWP ships — **one user story at a time** (US1 → US6).  
**Depends on:** `008-repo-grounded-assessment` (**shipped**, including 8.7 synth)  
**Design sections:** product-ux §1–§2 · deliverables (006) · repo evidence (008)  
**Clarify:** session 2026-11-28 defaults in spec (depth ≤ 2 allowlist; no new deliverable type; Docker≠Dim 12; user-reported labelling deferred)

## Summary

Make `gap_analysis` **honest** after 008: stop mapping missing packaging files to Dimension 12; separate **repo-covered** findings from **framework context** dumps; deepen allowlisted reads (depth ≤ 2) without full-repo RAG; report real framework version and in-scope concepts; mark Dim 12 / Phase 5 N/A for clearly local-only products; document the new fidelity rules. Same deliverable type; additive body fields only.

## Technical Context

**Language/Version**: Python 3.11+ (existing `lemo` package)  
**Primary Dependencies**: `DeliverableService` + `RepoEvidenceService` + `gap_synth` (008); framework `MANIFEST.json` / health version; Markdown export renderer  
**Storage**: No new durable store — ephemeral evidence per generate; exports under `assistant/outputs/`  
**Testing**: pytest unit/contract for mapping rules, export section split, depth-2 allowlist, version population, N/A applicability; fixtures under `assistant/tests/fixtures/` (monorepo nest + local-only README)  
**Target Platform**: Local MCP (Cursor / Claude Desktop)  
**Project Type**: Hexagonal modular monolith under `assistant/src/lemo/`  
**Performance Goals**: Bounded allowlist walk (root + depth ≤ 2 named basenames); fail fast; no whole-tree ingest  
**Constraints**: assistant-scoped writes; framework RO; no invent; no writes under `repo_path`; symlink escape refuse; Dim 12 mapping must follow framework sources  
**Scale/Scope**: One `repo_path` per generate; expand allowlist depth only; schema additive (`framework_context`, `applicability`, keep `covered` = repo-backed)  
**Deferred**: Full-repo RAG; user-reported vs repo-verified labelling; 008 US6 remote fetch; Claude UI icons

## Constitution Check

| Gate | Pre-design | Post-design |
|------|------------|-------------|
| Assistant-scoped paths | PASS | PASS — code/tests/docs/fixtures under `assistant/` |
| Framework/presentation isolation | PASS | PASS — `repo_path` RO; never write `framework/` |
| Framework authority / abstain | PASS | PASS — Docker≠Dim 12; N/A when out of scope; no invented ops doctrine |
| Hexagonal modular monolith | PASS | PASS — mapping/export rules in application/domain; MCP unchanged except options passthrough |
| Speckit define / AWP ship | PASS | PASS — plan/tasks define; ship US-by-US via AWP (`9.x`) |

## Project Structure

### Documentation (this feature)

```text
specs/009-gap-evidence-fidelity/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/gap-evidence-fidelity.md
├── checklists/requirements.md
├── spec.md
└── tasks.md                 # via /speckit-tasks (not this command)
```

### Source / deliverables (at ship, incremental by US)

```text
assistant/
  src/lemo/
    application/repo_evidence/
      service.py             # US3: depth ≤ 2 allowlisted collect
      gap_synth.py           # US1: remove Docker→Dim12; packaging vs ops
      applicability.py       # US5: local-only / N/A heuristics (NEW or module)
    application/deliverables/
      service.py             # US2/US4: split covered vs framework_context; version + concepts
    domain/deliverables/     # optional body field helpers / constants
  schemas/deliverables/      # additive body properties if additionalProperties false
  docs/
    install.md / README.md   # US6 fidelity notes
  tests/
    fixtures/
      mini_repo/             # existing 008
      mono_nested/           # nested compose / package README
      local_only_tool/       # README declares local stdio / no prod
    repo_evidence/
    deliverables/
```

**Structure Decision**: Extend existing `application/repo_evidence` + `application/deliverables` — no new top-level package or MCP tool.

## Complexity Tracking

None unjustified. Depth-2 allowlist (vs full ingest) and N/A applicability keep security/hex surface small while fixing observed false gaps.

## Approach (post-clarify) — ship one US at a time

1. **US1**: Rewrite `gap_synth` mapping — remove Docker/compose → `REF_DIM_12`; packaging absence → optional low packaging note **without** Dim 12 refs, or omit; Dim 12 only for ownership/monitoring/severity/recover signals (or abstain).
2. **US2**: Stop appending raw retrieval hits into `body.covered`; put them in `body.framework_context` (or equivalent); markdown export renders two sections; `covered` = repo-backed (+ local evidence paths).
3. **US3**: Extend `RepoEvidenceService.collect` to scan allowlisted basenames at depth 0..2 under resolved root (dirs only; skip hidden/`node_modules`/`.git`/venv); keep symlink escape refuse; relative paths in evidence.
4. **US4**: Resolve framework version from `MANIFEST.json` / existing framework reader (not `options.framework_version` alone); populate `in_scope_concepts` from situation + hit paths (Phase/Dimension ids) when identifiable.
5. **US5**: Applicability marks for Dim 12 / Phase 5 when local-only evidence or situation; suppress packaging noise under N/A.
6. **US6**: Docs + CHANGELOG Unreleased note for fidelity behaviour.

## Speckit ↔ AWP map (preview)

| Speckit slice | Story | AWP (suggested) |
|---------------|-------|-----------------|
| T-found-* | Foundation / schema additive | **9.0** |
| T-US1-* | US1 Dim mapping | **9.1** |
| T-US2-* | US2 export split | **9.2** |
| T-US3-* | US3 depth-2 allowlist | **9.3** |
| T-US4-* | US4 version + concepts | **9.4** |
| T-US5-* | US5 applicability | **9.5** |
| T-US6-* | US6 docs | **9.6** |

Exact T-ids land in `tasks.md` via `/speckit-tasks`.

## Phase 0 / 1 outputs

- [research.md](./research.md)
- [data-model.md](./data-model.md)
- [contracts/gap-evidence-fidelity.md](./contracts/gap-evidence-fidelity.md)
- [quickstart.md](./quickstart.md)

## Next

[`tasks.md`](./tasks.md) via `/speckit-tasks` → AWP backlog cards **9.0–9.6** → ship **one card at a time**.

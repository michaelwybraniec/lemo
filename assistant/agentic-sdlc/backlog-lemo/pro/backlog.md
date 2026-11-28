# Project Backlog

## Design source references

- **Canonical design:** [`../../../base.md`](../../../base.md) (`assistant/base.md`)
- **Speckit chronology:** [`../../../specs/SPECS.md`](../../../specs/SPECS.md)
- **Coverage check:** [`../../../specs/BASE-COVERAGE.md`](../../../specs/BASE-COVERAGE.md)
- **OQ tracker:** [`../../../specs/OPEN-QUESTIONS.md`](../../../specs/OPEN-QUESTIONS.md)
- Phase mapping: AWP Task 2 → Speckit `002`, … Task 7 → `007` (Task 1 = Phase 0, **completed**)
- **Ship complete through Phase 6 (2026-11-27):** Parents `1.0`–`7.0` under `tasks/completed/`. Speckit `001`–`007` shipped.
- **Active (2026-11-28):** Phase 11 / Speckit `012` **shipped** (`12.0`–`12.7`). Speckit `010`/`011` Client track separate. `008` US6 deferred.
- Phase 8 / Speckit `009` shipped (`9.0`–`9.6`, **9.8**, **9.9**).
- Phase 7 / Speckit `008` shipped (`8.0`–`8.5`, `8.7`; US6 deferred).

## Planned Tasks

*None — Phase 11 / Speckit `012` completed (`12.0`–`12.7`).*

## Unplanned Tasks

*No unplanned tasks yet*

## Completed Tasks

### Phase 0 — Speckit `001` (parent 1.0)
- [x] [Task 1.0: Phase 0 complete](tasks/completed/task-1.0.md) (incl. 1.1–1.8)

### Phase 1 — Speckit `002` (parent 2.0)
- [x] [Task 2.0: Framework inspection (parent)](tasks/completed/task-2.0.md)
- [x] [Task 2.1: Inventory tree + MANIFEST + samples](tasks/completed/task-2.1.md)
- [x] [Task 2.2: Draft inspection report skeleton](tasks/completed/task-2.2.md)
- [x] [Task 2.3: Explicit relationships](tasks/completed/task-2.3.md)
- [x] [Task 2.4: Implicit relationships](tasks/completed/task-2.4.md)
- [x] [Task 2.5: Mixed + catalogue/ID strategy](tasks/completed/task-2.5.md)
- [x] [Task 2.6: Attestation + handoffs](tasks/completed/task-2.6.md)
- [x] [Task 2.7: Checklist + phase close](tasks/completed/task-2.7.md)

### Phase 2 — Speckit `003` (parent 3.0)
- [x] [Task 3.0: Ingest / RAG / grounding (parent)](tasks/completed/task-3.0.md)
- [x] [Task 3.1: Dirs + ingest pipeline](tasks/completed/task-3.1.md)
- [x] [Task 3.2: Hybrid retrieval](tasks/completed/task-3.2.md)
- [x] [Task 3.3: Grounding policy + §5.1–5.4](tasks/completed/task-3.3.md)
- [x] [Task 3.4: Eval + ADR + OQ + verify](tasks/completed/task-3.4.md)

### Phase 3 — Speckit `004` (parent 4.0)
- [x] [Task 4.0: Hex + MCP (parent)](tasks/completed/task-4.0.md)
- [x] [Task 4.1: Scaffold + MCP tools + SQLite](tasks/completed/task-4.1.md)
- [x] [Task 4.2: Health + allowlist + stdio](tasks/completed/task-4.2.md)
- [x] [Task 4.3: Catalogue stub + lint + OQ](tasks/completed/task-4.3.md)
- [x] [Task 4.4: SC verify + handoff](tasks/completed/task-4.4.md)

### Phase 4 — Speckit `005` (parent 5.0)
- [x] [Task 5.0: Catalogue + skills (parent)](tasks/completed/task-5.0.md)
- [x] [Task 5.1: Catalogue entries from inspection](tasks/completed/task-5.1.md)
- [x] [Task 5.2: Browse / related + labelling](tasks/completed/task-5.2.md)
- [x] [Task 5.3: Skills schema + NL discovery](tasks/completed/task-5.3.md)
- [x] [Task 5.4: Docs §4.4 + OQ + verify](tasks/completed/task-5.4.md)

### Phase 5 — Speckit `006` (parent 6.0)
- [x] [Task 6.0: Capabilities + deliverables (parent)](tasks/completed/task-6.0.md)
- [x] [Task 6.1: Types + JSON Schemas](tasks/completed/task-6.1.md)
- [x] [Task 6.2: Generate + validate + render](tasks/completed/task-6.2.md)
- [x] [Task 6.3: MCP + refuse + export paths](tasks/completed/task-6.3.md)
- [x] [Task 6.4: Matrix + INDEX + OQ + verify](tasks/completed/task-6.4.md)

### Phase 6 — Speckit `007` (parent 7.0)
- [x] [Task 7.0: Packaging / ops / QA (parent)](tasks/completed/task-7.0.md)
- [x] [Task 7.1: Docker + compose](tasks/completed/task-7.1.md)
- [x] [Task 7.2: Non-Docker runtime](tasks/completed/task-7.2.md)
- [x] [Task 7.3: Security + diagnostics + local-mod](tasks/completed/task-7.3.md)
- [x] [Task 7.4: Eval + catalogue docs + OS + 15.6](tasks/completed/task-7.4.md)
- [x] [Task 7.5: OQ + SC + final close](tasks/completed/task-7.5.md)

### Phase 7 — Speckit `008` (cards 8.0–8.5)
- [x] [Task 8.0: Foundation — refuse codes / URL detect / schema](tasks/completed/task-8.0.md)
- [x] [Task 8.1: US1 — Refuse bare remote URLs](tasks/completed/task-8.1.md)
- [x] [Task 8.2: US2 — Local repo_path evidence](tasks/completed/task-8.2.md)
- [x] [Task 8.3: US3 — Codebase current-state skill](tasks/completed/task-8.3.md)
- [x] [Task 8.4: US4 — Operator docs](tasks/completed/task-8.4.md)
- [x] [Task 8.5: US5 — Market framing bounds](tasks/completed/task-8.5.md)
- [x] [Task 8.7: Local-evidence → concrete gaps](tasks/completed/task-8.7.md)

### Phase 11 — Speckit `012` (cards 12.0–12.7)
- [x] [Task 12.0: Foundation — allowlist / ADR stub / no run_skill](tasks/completed/task-12.0.md)
- [x] [Task 12.1: US1 — Three-mode contract docs](tasks/completed/task-12.1.md)
- [x] [Task 12.2: US2 — SkillEntry fields + validate](tasks/completed/task-12.2.md)
- [x] [Task 12.3: US3 — Domain ship-set + spine skills](tasks/completed/task-12.3.md)
- [x] [Task 12.4: US4 — Anthropic SKILL dual packaging](tasks/completed/task-12.4.md)
- [x] [Task 12.5: US5 — Trajectory + MCP read-only evals](tasks/completed/task-12.5.md)
- [x] [Task 12.6: US6 — Client invoke handoff for 011](tasks/completed/task-12.6.md)
- [x] [Task 12.7: Polish — SPECS / regressions / close 012](tasks/completed/task-12.7.md)

### Phase 8 — Speckit `009` (cards 9.0–9.6)
- [x] [Task 9.0: Foundation — schema / fixtures / mapping stub](tasks/completed/task-9.0.md)
- [x] [Task 9.1: US1 — Dim / packaging mapping](tasks/completed/task-9.1.md)
- [x] [Task 9.2: US2 — Covered vs framework context](tasks/completed/task-9.2.md)
- [x] [Task 9.3: US3 — Depth-2 allowlist](tasks/completed/task-9.3.md)
- [x] [Task 9.4: US4 — Framework version + concepts](tasks/completed/task-9.4.md)
- [x] [Task 9.5: US5 — Local-only applicability](tasks/completed/task-9.5.md)
- [x] [Task 9.6: US6 — Docs + SPECS close](tasks/completed/task-9.6.md)
- [x] [Task 9.8: Evidence fidelity polish](tasks/completed/task-9.8.md)
- [x] [Task 9.9: Reconcile concepts vs applicability](tasks/completed/task-9.9.md)


---

**Project Goals:** Deliver Lemo grounded in the Markdown framework via local MCP; framework-only grounding; hexagonal modular monolith; assistant-only paths  
**Technology Stack:** Python, MCP (stdio), Claude Desktop, ChromaDB, SQLite, local embeddings, Docker/Compose, JSON Schema, Markdown, Mermaid, Speckit, AWP  
**Success Criteria:** Phases 1–6 shipped via AWP with Speckit defines; no writes to framework/ or presentation/  
**Location:** `backlog-lemo/pro/backlog.md`

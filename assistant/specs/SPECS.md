# Lemo Speckit features — chronology

**Canonical design:** [`_shared/design-source/base.md`](./_shared/design-source/base.md) ≡ `assistant/base.md`  
**Coverage:** [`BASE-COVERAGE.md`](./BASE-COVERAGE.md) · **OQs:** [`OPEN-QUESTIONS.md`](./OPEN-QUESTIONS.md) · **UX:** [`../docs/product-ux.md`](../docs/product-ux.md)

**Mode:** All feature defines **Excellent** (2026-11-27) — checklists, schemas starter, constitution v1.1. OQ tracker complete (134/134 + §22). Ship via AWP in order.

| Order | Feature | Define grade | Ship |
|------:|---------|--------------|------|
| 0 | [`001-lemo-full-product`](./001-lemo-full-product/) | **Excellent** (program) | n/a |
| 1 | [`002-framework-inspection`](./002-framework-inspection/) | **Excellent** | **shipped** 2026-11-27 |
| 2 | [`003-rag-grounding`](./003-rag-grounding/) | **Excellent** | **shipped** 2026-11-27 (AWP 3.1–3.4; ADR-0001) |
| 3 | [`004-mcp-hex-core`](./004-mcp-hex-core/) | **Excellent** | **shipped** 2026-11-27 (AWP 4.1–4.4; ADR-0002/0003) |
| 4 | [`005-catalogue-skills`](./005-catalogue-skills/) | **Excellent** | **shipped** 2026-11-27 (AWP 5.1–5.4; ADR-0004) |
| 5 | [`006-capabilities-deliverables`](./006-capabilities-deliverables/) | **Excellent** (evidence-gated) | **shipped** 2026-11-27 (AWP 6.1–6.4; ADR-0005) |
| 6 | [`007-packaging-ops-qa`](./007-packaging-ops-qa/) | **Excellent** | **shipped** 2026-11-27 (AWP 7.1–7.5; ADR-0006) |
| 7 | [`008-repo-grounded-assessment`](./008-repo-grounded-assessment/) | **Excellent** (define) | **shipped** 2026-11-28 (AWP **8.0**–**8.5**, **8.7** local-gap synth; US6 deferred) |
| 8 | [`009-gap-evidence-fidelity`](./009-gap-evidence-fidelity/) | **Excellent** (define) | **shipped** 2026-11-28 (AWP **9.0**–**9.6**) |
| 9 | [`010-lemo-client-surface`](./010-lemo-client-surface/) | **Excellent** (define + plan + tasks) | **shipped (engineering)\*** 2026-11-28 — P0 contracts, unknowns/US11, FR-032 propose, first-paint, SC-002/041; \*journeys/skills depth + human SC-003/007/009 open; see VERIFICATION.md |
| 10 | [`011-client-workspace-depth`](./011-client-workspace-depth/) | **Excellent** (specify + plan + tasks) | **shipped (engineering)** 2026-11-28 — remaining harden (evidence/orient gates, refuse fidelity, SC-010, scopeState); human SC open |
| 11 | [`012-skills-portable-contract`](./012-skills-portable-contract/) | **Excellent** (specify + plan + tasks) | **shipped** 2026-11-28 — AWP `12.0`–`12.7`; three modes, Domain ship set, SKILL export, trajectory/MCP evals, 011 handoff |

## How to work

1. **Use Speckit** for defines (skills: specify/plan/tasks/clarify/analyze/checklist). Each feature `tasks.md` includes a **Speckit ↔ AWP map**.
2. **Ship with AWP** (`awp next`) — cards implement the mapped Speckit T-ids. No `/speckit-implement`.
3. After a card closes, tick the matching Speckit T-ids in that feature’s `tasks.md`.
4. When resolving an OQ with evidence, update `OPEN-QUESTIONS.md` and tick `base.md` §20 in the same commit.
5. Do not invent framework content; provisional defaults are labelled provisional.

**Handoff 003→004:** Ingest/RRF/grounding ports + CLI under `assistant/src/`; index `assistant/data/index/`; eval in `assistant/tests/evaluation/` + `docs/evaluation/`; ADR-0001. Next: Speckit `004` / AWP **4.1**.

**Handoff 004→005:** Hex package `assistant/src/lemo/`; MCP stdio tools health/search/explain; catalogue registry CI+health; ADR-0002/0003; Inspector/stdio smoke in `docs/mcp-capability-catalogue.md`. Next: Speckit `005-catalogue-skills` / AWP **5.1**.

**Handoff 005→006:** Catalogue rebuild + browse/related; curated `skills.json` + `skills_discover`; §4.4 v1 (inferred labelled, no maintainer gate); ADR-0004; docs `skills-catalogue.md` + MCP catalogue. Next: Speckit `006-capabilities-deliverables` / AWP **6.1**.

**Handoff 006→007:** Curated capability matrix + GapAnalysis E2E (generate/validate/render); MCP `capability_list` / `generate_deliverable` / `validate_deliverable` + `lemo://outputs/index`; append-only INDEX; ADR-0005; docs `capability-matrix.md`. Next: Speckit `007-packaging-ops-qa` / AWP **7.1**.

**Handoff 007 complete:** Docker + native install; diagnostics + content-hash local-mod; tags-only updates; confidential MCP redact; pytest eval ship gate; ADR-0006; docs `install.md` / `security.md`. Program packaging track closed 2026-11-27.

**Handoff 007→008:** Packaging/ops/QA closed; GapAnalysis E2E exists but cannot ground on a local product repo and thrashs on bare GitHub URLs. Next: Speckit `008-repo-grounded-assessment` — **US1** refuse remote URL, then **US2** `repo_path`, then US3–US5; US6 remote fetch deferred.

**Handoff 008 complete:** Remote URL refuse; `options.repo_path` thin evidence; curated codebase skill; operator docs; market abstain bounds. US6 authenticated remote fetch remains deferred.

**Handoff 009→010:** Gap fidelity shipped; Client surface next for operator workspace UI.

**Handoff 010 engineering ship\*.** Closed: P0 contracts, unknowns sanitize (US11), scope mega-cap + map `propose` soft-confirm (FR-032), first-paint, SC-002/041, SMOKE. Asterisk: journeys/skills still shallow; marketing full ship still needs human SC-007/003/009. See `010-lemo-client-surface/VERIFICATION.md`. `008` US6 deferred.

**Handoff 010→011:** Speckit `011-client-workspace-depth` **shipped (engineering)** 2026-11-28 — remaining harden (evidence/orient gates, refuse→review, SC-010 journey/skill caps, Advance `scopeState`, Unknowns default-open). Human SC-007/003/009/001/006 confirmatory remain open. `008` US6 deferred.

**Handoff 011↔012:** `012` owns skills contract, schema fields, Anthropic-shaped export, trajectory/MCP evals, and Client invoke handoff docs. `011` US3 Client micro-flow shipped against curated skills; deepen via `012` schema without inventing `run_skill` MCP.

**Active now:** `011` engineering ship · `010` engineering\* (human SC open) · `008` US6 deferred.  
**012 shipped:** portable skills contract — handoff [`../docs/handoff-011-skill-invoke.md`](../docs/handoff-011-skill-invoke.md)

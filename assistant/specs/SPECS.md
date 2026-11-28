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
| 9 | [`010-lemo-client-surface`](./010-lemo-client-surface/) | **Excellent** (define + plan) | **plan complete** 2026-11-28 — `assistant/client/` + localhost HTTP; tasks next |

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

**Active now:** Speckit `009` (fidelity) ship track · Speckit `010-lemo-client-surface` **plan complete** (`/speckit-tasks` next; AWP **10.0–10.7**) · `008` US6 remote fetch deferred.

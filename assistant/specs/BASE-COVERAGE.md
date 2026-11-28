# base.md → Speckit coverage (prepare-all-specs)

**Canonical design:** [`../base.md`](../base.md)  
**OQ tracker:** [`OPEN-QUESTIONS.md`](./OPEN-QUESTIONS.md)  
**UX defaults:** [`../docs/product-ux.md`](../docs/product-ux.md)

**Rule:** Every decided section is owned. Open questions stay open in `base.md` §20 until evidence; provisional defaults live in research/docs/OPEN-QUESTIONS.

| base.md | Owned by | Define depth | Ship |
|---------|----------|--------------|------|
| Document purpose | `001`, `002` | strong | — |
| §1 Vision / goals | `001` + `docs/product-ux.md` | **provisional defaults** | confirm later |
| §2 Users / UX | `001` + `docs/product-ux.md` | **provisional defaults** | confirm later |
| §3 Framework source | `002` | strong | **shipped** (inspection report + inventory 2026-11-27) |
| §4 Knowledge catalogue | `002` inspect → `005` | strong scaffold; hybrid ID from `002` | **shipped** 2026-11-27 (AWP 5.1–5.4; ADR-0004) |
| §4.4 Maintainer review | `005`/`007` | provisional: no gate v1 | **v1 shipped** (labelled; no gate); optional review → `007` |
| §5 Framework-only answers | `003` | **policy table 5.1–5.4** + locked abstain | **shipped** (GroundingPort + eval 2026-11-27) |
| §6 Retrieval / RAG | `003` | **options + defaults 6.1–6.8**; ADR-0001 | **shipped** (ingest/RRF/CLI; 6.1–6.2 via ADR; 6.3–6.8 provisional) |
| §7 Skills | `005` + `012` | curated skills + discover + portable contract | **shipped** 005; **012** three modes / dual packaging / trajectory (AWP 12.0–12.7) |
| §8 Capabilities | `006` | curated matrix (clarify 2026-11-27); evidence-gated enable | **shipped** 2026-11-27 (AWP 6.1–6.4; `capability-matrix.md`) |
| §9 Deliverables | `006` | GapAnalysis E2E only; MD/Mermaid; INDEX append-only; **9.12** no PM | **shipped** 2026-11-27 (AWP 6.1–6.4; ADR-0005) |
| §10 MCP | `004` (+`005`/`006` ext) | **tools v0+005/006**; **10.6** live catalogue; **10.7** MCP vs files | **shipped** v0+catalogue/skills/deliverables (004–006); Desktop matrix → `007` |
| §11 Hex architecture | `004` | package layout | **shipped** 2026-11-27 (ADR-0002 + domain import lint) |
| §12 Local stores | `003`/`004`/`007` | Chroma+FTS+app sqlite v0 | **shipped** retention default keep-until-delete (`007` 2026-11-27) |
| §13 Versioning | `007` | tags-only updates; content-hash local-mod | **shipped** 2026-11-27 (AWP 7.3–7.5; ADR-0006) |
| §14 Install / Docker | `007` | Desktop MCP document-only; OS matrix notes | **shipped** 2026-11-27 (AWP 7.1–7.2, 7.4) |
| §15 Security | `007` | **15.6** local-LLM not req; confidential MCP redact | **shipped** 2026-11-27 (AWP 7.3–7.4) |
| §16 Diagnostics | `004`+`007` | health → full DiagnosticReport + content-hash mods | **shipped** 2026-11-27 (MCP `diagnostics`) |
| §17 QA / eval | `003`+`007` | pytest seeded suite = ship gate | **shipped** 2026-11-27 (AWP 7.4) |
| §18 Documentation | `docs/` + `005`/`006`/`007` | install/security/eval + catalogues | **shipped** packaging slice 2026-11-27 |
| §19 Decisions | `001` + all | done | — |
| §20 Checklist | `OPEN-QUESTIONS.md` | tracked (not falsely closed) | evidence-driven |
| §21 Relationships | `002` | **model resolved (mixed)**; inspection accepted 2026-11-27 | **shipped** |
| §22 Guardrails | constitution + README; OQ **22.1–22.3 resolved** | done | — |
| Clarifications | `002`/`003`/`007` | in specs | — |

## Define quality bar (**excellent** — 2026-11-27)

| Feature | research | data-model | contracts | spec | grade |
|---------|----------|------------|-----------|------|-------|
| `001` | locked decisions | shared entities | program | full FRs | **Excellent** |
| `002` | inventory research | inventory+report | inspection report | 3 stories + SC-005 | **Excellent** |
| `003` | policy+options | full chunk/hit/result | ports+eval fixtures | 3 stories + SC-005 | **Excellent** |
| `004` | layout+MCP v0 | HealthReport+DDL | tools v0 normative | 3 stories + SC-005 | **Excellent** |
| `005` | schema+§4.4 | concept/rel/skill | MCP+validate rules | 3 stories; **shipped** 2026-11-27 | **Excellent** |
| `006` | matrix+formats | deliverable+INDEX | schemas+refuse | 3 stories; **shipped** 2026-11-27 (ADR-0005) | **Excellent** |
| `007` | matrix+security | diagnostics/eval/config | install+security | 3 stories; **shipped** 2026-11-27 (ADR-0006) | **Excellent** |

# Implementation Plan: Repo-grounded assessment

**Branch**: `008-repo-grounded-assessment` | **Date**: 2026-11-28 | **Spec**: [spec.md](./spec.md)

**Canonical design:** [`../../../base.md`](../../../base.md) (`assistant/base.md`)  
**Program:** [`../001-lemo-full-product/`](../001-lemo-full-product/) · **OQ:** [`../OPEN-QUESTIONS.md`](../OPEN-QUESTIONS.md) · **Chronology:** [`../SPECS.md`](../SPECS.md)  
**Execution:** Speckit defines; AWP ships — **one user story at a time** (US1 → US5; US6 deferred).  
**Depends on:** `006-capabilities-deliverables`, `007-packaging-ops-qa` (**shipped**)  
**Design sections:** product-ux §1–§2 · skills (005) · deliverables (006) · security/allowlist (007)  
**Clarify:** session 2026-11-28 defaults in spec (local path only; refuse bare URL; no new deliverable type; US6 deferred)

## Summary

Stop remote-URL thrash and ground `gap_analysis` on an optional **read-only local `repo_path`**: detect/refuse bare GitHub (and similar) URLs without a path; thin allowlisted file reads under that path; cite local evidence separately from framework sources; add a curated codebase→Phase 1/Dimensions skill; document the operator ask; keep market claims inside framework coverage (abstain otherwise). No full-repo RAG ingest and no authenticated remote fetch in MVP.

## Technical Context

**Language/Version**: Python 3.11+ (existing `lemo` package)  
**Primary Dependencies**: Existing DeliverableService + MCP stdio tools (004–006); curated `skills.json` (005); Health/diagnostics patterns (007)  
**Storage**: No new durable store for MVP — local evidence is ephemeral per generate; exports remain under `assistant/outputs/` + append-only INDEX  
**Testing**: pytest unit/contract for URL refuse codes, path validation, allowlist reads, skill load; fixture mini-repo under `assistant/tests/fixtures/`; extend eval ship gate lightly for refuse + local-cite cases  
**Target Platform**: Local MCP (Cursor / Claude Desktop); operator provides absolute local checkout  
**Project Type**: Hexagonal modular monolith under `assistant/src/lemo/`  
**Performance Goals**: Thin reads only (≤ documented allowlist files; fail fast on missing path); no whole-tree walk  
**Constraints**: assistant-scoped writes only; framework RO; no invent; no writes under `repo_path`; symlink escape refuse; confidential MCP redaction unchanged  
**Scale/Scope**: One optional `repo_path` per generate; v1 file allowlist small (README*, package.json, pyproject.toml, Cargo.toml, go.mod, composer.json, nuxt.config.*, next.config.*, Dockerfile, compose*.y*ml)  
**Deferred**: US6 authenticated remote fetch; full-repo ingest into Chroma; new `market_adoption` deliverable type

## Constitution Check

| Gate | Pre-design | Post-design |
|------|------------|-------------|
| Assistant-scoped paths | PASS | PASS — code/tests/docs/fixtures under `assistant/` |
| Framework/presentation isolation | PASS | PASS — `repo_path` read-only; never write `framework/` |
| Framework authority / abstain | PASS | PASS — market claims abstain without sources; local evidence ≠ framework invention |
| Hexagonal modular monolith | PASS | PASS — repo evidence + URL policy in application/domain; MCP adapter only passes options |
| Speckit define / AWP ship | PASS | PASS — plan/tasks define; ship US-by-US via AWP |

## Project Structure

### Documentation (this feature)

```text
specs/008-repo-grounded-assessment/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/repo-grounded-gap-analysis.md
├── checklists/requirements.md
├── design-source/
├── spec.md
└── tasks.md                 # via /speckit-tasks (not this command)
```

### Source / deliverables (at ship, incremental by US)

```text
assistant/
  src/lemo/
    domain/deliverables/       # optional local_evidence fields / refuse codes
    application/deliverables/  # URL detect + repo_path gate in generate
    application/repo_evidence/ # NEW: resolve path, allowlist read, LocalEvidenceRef[]
    adapters/mcp_stdio/        # options.repo_path passthrough (already options dict)
  data/catalogue/skills.json   # + codebase assessment skill (US3)
  schemas/deliverables/        # optional schema additive fields if needed
  docs/
    install.md / README.md     # US4 snippet
    mcp-capability-catalogue.md# refuse codes note
  tests/
    fixtures/mini_repo/        # README + package.json
    deliverables/              # URL refuse, path missing, local cite
    skills/                    # new skill discover/load
  tests/evaluation/            # light ship-gate cases for US1/US2
```

## Complexity Tracking

None unjustified. Thin allowlist (vs full ingest) and deferred remote fetch are intentional to keep hex boundaries and security surface small.

## Approach (post-clarify) — ship one US at a time

1. **US1**: Detect remote repo URL in situation/options; if no usable `repo_path` → structured refuse (`remote_repo_url_without_path`); zero exports.
2. **US2**: Validate `repo_path` (absolute dir, no symlink escape); read allowlisted files; attach `local_evidence` to generate path; framework retrieval unchanged; RO attest.
3. **US3**: Curated skill entry with Phase 1 + Dimensions refs; discover tests.
4. **US4**: Docs snippet (root README and/or `assistant/docs/install.md` + CHANGELOG).
5. **US5**: Tighten generate/grounding for market-only asks (abstain/partial when no framework hits for market claims); reuse grounding policy.
6. **US6**: Track only — no implementation in this feature’s MVP close.

## Speckit ↔ AWP map (preview)

| Speckit slice | Story | AWP (suggested) |
|---------------|-------|-----------------|
| T-US1-* | US1 refuse URL | **8.1** |
| T-US2-* | US2 repo_path | **8.2** |
| T-US3-* | US3 skill | **8.3** |
| T-US4-* | US4 docs | **8.4** |
| T-US5-* | US5 market bounds | **8.5** |
| — | US6 deferred | backlog only |

Exact T-ids land in `tasks.md` via `/speckit-tasks`.

## Phase 0 / 1 outputs

- [research.md](./research.md)
- [data-model.md](./data-model.md)
- [contracts/repo-grounded-gap-analysis.md](./contracts/repo-grounded-gap-analysis.md)
- [quickstart.md](./quickstart.md)

## Next

[`tasks.md`](./tasks.md) ready → ship **8.0** (T004–T008) then **US1 / 8.1** only; stop and validate before US2.

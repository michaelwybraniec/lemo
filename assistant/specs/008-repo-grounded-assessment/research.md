# Research: Repo-grounded assessment (008)

**Date**: 2026-11-28 · **Spec**: [spec.md](./spec.md)

## R1 — Remote URL without local path

**Decision**: Refuse with structured code `remote_repo_url_without_path` when situation and/or options contain a remote git-host URL and no usable `repo_path`.

**Rationale**: Observed agent loops (GitHub API Forbidden/404) waste turns and invent context. Lemo is local-first; clone is the operator’s job.

**Alternatives considered**:
- Soft warn and continue situation-only → still invites invented “assessment of the repo”
- Attempt `gh`/HTTPS fetch in-tool → auth scope hell; deferred to US6

## R2 — Where `repo_path` lives in the API

**Decision**: Pass `options.repo_path` (absolute filesystem path string) into existing `generate_deliverable(type, situation, options)`.

**Rationale**: 006 already has `options`; MCP schema needs no new top-level tool; hex DeliverableService remains the gate.

**Alternatives considered**:
- New MCP tool `assess_repo` → duplicates gap_analysis surface
- Situation-only convention (`REPO_PATH=…`) → fragile parsing

## R3 — Local evidence depth (v1)

**Decision**: Thin allowlist of entry filenames/patterns only; no recursive full-tree ingest into Chroma in 008.

**Rationale**: Constitution + security: least privilege; gap analysis needs product intent signals (README/manifests/config), not AST. Full ingest is a future feature.

**Alternatives considered**:
- Reuse RAG ingest pipeline on customer tree → mixes indexes, large surface, slow
- LLM “list dir and pick” unbounded → non-deterministic and risky

## R4 — Citing local vs framework sources

**Decision**: Keep framework `sources` as today; add optional `body.local_evidence` (or top-level optional field if schema requires) listing `{path, note}` under the repo. Do not put local paths into framework `sources`.

**Rationale**: Framework authority must stay distinguishable; local files are product evidence, not framework Markdown.

**Alternatives considered**:
- Stuff local paths into `sources` → pollutes grounding / catalogue_match semantics
- Side-channel only in MCP wrapper message → lost on validate/export

## R5 — Path safety

**Decision**: Require absolute path; `Path.resolve()`; refuse if not a directory; refuse symlink escape outside the resolved root’s realpath for reads (only open files under resolved `repo_path`). Optional future: env `LEMO_REPO_ALLOWLIST` roots — v1 may accept any absolute dir the operator explicitly passed (trust the operator) while still blocking symlink escape out of that root.

**Rationale**: Matches 007 least-privilege spirit without blocking legitimate checkouts under `~/Documents`.

**Alternatives considered**:
- Hard-code only under `$HOME/Documents/GitHub` → too narrow
- Allow relative paths → ambiguous cwd under MCP clients

## R6 — URL detection heuristic

**Decision**: Treat as remote locator if situation or `options.repo_url` matches common host patterns (`github.com`, `gitlab.com`, `bitbucket.org`, `raw.githubusercontent.com`) or `git@host:` SSH form — case-insensitive. If **both** URL and valid `repo_path` present → proceed with local path (do not refuse).

**Rationale**: Covers the failure case; SSH form common in paste; dual input must prefer local.

## R7 — Market / adoption bounds (US5)

**Decision**: No new deliverable type. Reuse grounding/abstain: if retrieval yields no framework hits for market claims, recommendations must abstain/partial; Dim 9 / Phase docs only when retrieved.

**Rationale**: product-ux §1; ADR-0005 keeps GapAnalysis as E2E type.

## R8 — Skill (US3)

**Decision**: Add curated SkillEntry `skill-codebase-current-state` with refs to Phase 01 + twelve-dimensions index (+ optionally Dim 09 business alignment path).

**Rationale**: 005 invariant — curated only, mandatory `framework_refs`.

## R9 — US6 remote fetch

**Decision**: Deferred; not in tasks MVP close criteria.

**Rationale**: Auth/token lifecycle and mirror hygiene exceed 008 MVP value once local path works.

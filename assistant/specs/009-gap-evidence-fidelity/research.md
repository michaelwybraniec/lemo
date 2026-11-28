# Research: Gap evidence fidelity (009)

**Date**: 2026-11-28 · **Spec**: [spec.md](./spec.md)

## R1 — Docker / packaging ≠ Dimension 12

**Decision**: Remove the synth rule that emits a Dim 12 gap when Dockerfile/compose are absent. Dimension 12 findings may only reference ownership, monitoring/alerting, severity/escalation, recovery/DR, runbooks, or post-incident learning **when** framework sources support that framing. Packaging absence is either omitted, labelled “not evidenced for packaging,” or tied only to framework paths that actually discuss packaging (today: typically none → prefer omit or unknown).

**Rationale**: Observed operator sessions correctly used `explain_topic` and found Dim 12 scorecard/Phase 5 say nothing about Docker. Current `gap_synth` actively mis-cites Dim 12.

**Alternatives considered**:
- Keep Docker gap but change refs to Phase 5 only → still invents packaging doctrine
- Always recommend Compose because Lemo prefers Docker in constitution → constitution is assistant ops, not Twelve Dimensions product assessment

## R2 — Covered vs framework context

**Decision**: `body.covered` = repo-backed items only (from local synth + evidence paths). Retrieval hit excerpts go to `body.framework_context[]` with `{description|excerpt, framework_refs}`. Markdown export: `## Covered (repo)` and `## Framework context` (names may vary; must be distinct). Cap context items (e.g. ≤5) as today.

**Rationale**: `DeliverableService` currently appends hit text into `covered`, which operators read as “your product has this.”

**Alternatives considered**:
- Prefix descriptions with `[framework]` in the same list → still mixed; agents ignore prefixes
- Drop framework passages from the export entirely → loses orientation value for agents

## R3 — Allowlist depth ≤ 2

**Decision**: Keep basename allowlist from 008; collect matches under `repo_path` at relative depth 0, 1, and 2. Skip directory names: `.git`, `node_modules`, `.venv`, `venv`, `__pycache__`, `.tox`, `dist`, `build`, `.cursor`, and other dotted dirs. Preserve symlink-escape refuse. Evidence `path` is relative POSIX from `repo_path` (e.g. `assistant/docker-compose.yml`).

**Rationale**: Monorepo roots only saw root README; nested Compose/README exist one level down. Depth 2 covers `apps/web/package.json` without unbounded walk.

**Alternatives considered**:
- Full recursive walk of allowlisted names → cost + surprise on huge trees
- Only first-level subdirs → misses `apps/web/`
- Operator-supplied glob → new API surface; defer

## R4 — Framework version on deliverables

**Decision**: When generating, read version from framework `MANIFEST.json` via existing framework reader / path config (same source catalogue rebuild uses). Use `options.framework_version` only as explicit override. Fallback `unknown` only when MANIFEST unreadable — then set a grounding note.

**Rationale**: Today `framework_version=str(options.get("framework_version") or "unknown")` always yields unknown in MCP runs.

**Alternatives considered**:
- Pin assistant package version instead → wrong field (framework vs app)
- Require caller to pass version → agents never do

## R5 — In-scope concepts

**Decision**: Derive a small list from (a) situation keyword/Phase–Dimension mentions and (b) retrieved hit paths (e.g. `dimensions/12-…`, `phases/01-…`). Store as `body.in_scope_concepts` objects or strings consistent with existing schema. If none derived after retrieval, leave empty **and** add a short note in grounding/validation rather than inventing concepts.

**Rationale**: Spec requires non-empty when situation clearly names Phase/Dim; empty + silent is the current bug.

**Alternatives considered**:
- Full catalogue browse every generate → heavy; overkill for MVP
- Only options.in_scope_concepts → agents don’t pass it

## R6 — Local-only applicability (US5)

**Decision**: Heuristic N/A for Dim 12 / Phase 5 when README/situation strongly indicates local-only / no production deployment (keywords: `local MCP`, `stdio`, `no production`, `workstation`, `not deployed`). Emit `body.applicability[]` with `{scope, status: out_of_scope|unknown|in_scope, reason, framework_refs?}`. When out_of_scope, do not emit packaging or Dim 12 “missing ops” gaps for that scope.

**Rationale**: Assessing Lemo-like tools against Phase 5 produces false gaps; production products must not get a free N/A.

**Alternatives considered**:
- Always N/A Dim 12 without production deploy files → too aggressive for apps that omit Docker but run in prod
- Require human confirmation every time → soft-confirm already in agent prompt; export should still be safe default

## R7 — Schema strategy

**Decision**: Additive optional body fields (`framework_context`, `applicability`); keep `covered`/`gaps`/`recommendations`. If JSON Schema has `additionalProperties: false`, bump schema properties in the same US that first writes the field (likely US2 / US5). No new deliverable `type`.

**Rationale**: Matches 008 additive pattern; validate_deliverable must stay green.

## R8 — Docs (US6)

**Decision**: Short fidelity subsection in assistant install/README (and root if it documents gap analysis): evidence depth, covered vs context, Dim 12 mapping, local-only N/A. CHANGELOG Unreleased bullet.

**Rationale**: Agents copy docs into prompts; wrong docs recreate Docker→Dim 12 myths.

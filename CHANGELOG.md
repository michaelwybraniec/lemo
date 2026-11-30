# Changelog

Two version tracks:
- **Framework** — `framework/MANIFEST.json` (headings like `## 2.1 — …`).
- **Assistant (MCP)** — `assistant/pyproject.toml` (headings like `## Assistant X.Y.Z — YYYY-MM-DD`).

Ship with: `python assistant/scripts/release.py --bump minor` (add `--push` to publish tag + GitHub Release).
Deep product history lives in Speckit/AWP under `assistant/`.

## Unreleased

## Assistant 0.2.0 — 2026-11-30 (framework 2.1)

### Added
- Speckit `010-lemo-client-surface` **partial ship / MVP+** (ADR-0007): `lemo-client` + multi-pane Client; hardened stubs (SSE, compare, print HTML, skill invoke, journeys 1–7, LlmPort polish, drafts, backup); UI/API bugfixes; SC-002 smoke tests. Full SC human gates still open.
- Chat-first Client chrome: stable await→scope header (no hero remorph), reserved memory/guide rows, packed centered thread, resizable rail, result drawer.
- Speckit `011-client-workspace-depth` design pack + verification notes (workspace depth follow-on).
- Portable skills contract (Phase 11 / Speckit 012 lane): curated ship-set, Anthropic `SKILL.md` dual packaging, MCP read-only evals.
- Root README rewritten as **Lemo** monorepo map (Quick start, Shape Mermaid, Dimensions / Phases / Parts tables, credits, dual-license note).
- Credits table: Category → What we use → Names; SBI (CCL / Weitzel / Dorn) vs SBIN (David Daupeyroux); David Pereira; Ravi Mehta.
- JointJS / `presentation/` hierarchy viewer removed; shape lives in root README only.
- Lemo assistant (`assistant/`): Apache-2.0 + NOTICE, CONTRIBUTING, brand assets, architecture docs, native install scripts (print MCP snippet; no Desktop autoconfig write), security note.
- MCP product surface: framework search/explain, catalogue, skills, capabilities, GapAnalysis generate/validate; Docker Compose RO mounts; eval ship gate.
- After rename to the `lemo` repo: point Cursor/Desktop MCP `command` at `assistant/.venv/bin/lemo-mcp` and `LEMO_FRAMEWORK_PATH` at `framework/` under this checkout; recreate `.venv` if shebangs still reference an old path (e.g. `one-front-framework`).
- Repo-grounded gap analysis (008): refuse bare remote GitHub URLs; optional `options.repo_path` thin local evidence; curated `skill-codebase-current-state`; operator docs in install.md / README.
- Gap analysis **8.7**: synthesize concrete Phase 1 / Dimensions 8–9–12 gaps from allowlisted local files (not empty gaps + raw retrieval dump).
- Gap analysis **9.9**: drop `in_scope_concepts` that applicability marks `out_of_scope` (e.g. Dim 12 on local-only tools).
- Gap analysis **9.8**: exclude `framework/` from product evidence; credit pyproject/Docker packaging in covered; map situation keywords → Dim 8/9/12.
- Gap analysis **009** fidelity: depth ≤ 2 allowlist; `covered` vs `framework_context`; no Docker→Dimension 12; MANIFEST framework version + in-scope concepts; local-only Dim 12/Phase 5 applicability.

## 2.1 — Operability pack

- Split canonical docs into `framework/` with `MANIFEST.json` (2.0→2.1 structure).
- Thickened Phase 1–7 playbooks (entry/exit, checklist, artifacts, owners, related Dimensions).
- Added `framework/templates/` working pack (User Spec, agent definition, ADR, current-state, promote gate, postmortem).
- Added maturity scorecard (Dimensions 0–4), role-based 30/60/90 paths, and one Agentic SDLC worked example.
- Added `scripts/check-manifest.py` + GitHub Action to verify every MANIFEST path exists.

## 2.0 — Framework document

- AI-Native Engineering Management & Operating Framework (comprehensive working version).

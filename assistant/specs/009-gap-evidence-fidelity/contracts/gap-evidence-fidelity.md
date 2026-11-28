# Contract: Gap evidence fidelity (009)

Extends [`../../008-repo-grounded-assessment/contracts/repo-grounded-gap-analysis.md`](../../008-repo-grounded-assessment/contracts/repo-grounded-gap-analysis.md).

## MCP tool — `generate_deliverable` (behaviour deltas)

**Input**: unchanged (`type=gap_analysis`, `situation`, `options.repo_path`, …).

### Normative — Dimension mapping (US1)

1. Absence of Dockerfile / compose / equivalent allowlisted packaging filenames MUST NOT produce a gap or recommendation that cites Dimension 12 framework paths as the sole justification.
2. Dimension 12 gaps/recommendations MUST relate to ownership, monitoring/observability, severity/escalation, recovery/DR, runbooks, or post-incident learning, with framework refs that support that claim — or the area MUST be abstained / marked unknown / out_of_scope.

### Normative — Export sections (US2)

3. Successful body MUST treat `covered` as **repo-backed** findings only.
4. Framework retrieval excerpts MUST appear under `body.framework_context` (array of `{description, framework_refs}`), not under `covered`.
5. Markdown export MUST render distinct headings for repo covered vs framework context.

Example shape (illustrative):

```json
{
  "body": {
    "covered": [
      {
        "description": "README present — baseline product documentation signal",
        "framework_refs": ["part-07-implementation-and-roadmap/phases/01-understand-current-state.md"],
        "local_evidence_paths": ["README.md"]
      }
    ],
    "framework_context": [
      {
        "description": "### 12 — Technical Operations…",
        "framework_refs": ["overview/maturity-scorecard.md"]
      }
    ],
    "gaps": [],
    "recommendations": []
  }
}
```

### Normative — Allowlist depth (US3)

6. Allowlisted basenames MAY be read at relative depth 0..2 under resolved `repo_path`.
7. Directory skip list MUST include at least: `.git`, `node_modules`, `.venv`, `venv`, `__pycache__`, `dist`, `build`.
8. Symlink escape outside resolved root → `repo_path_forbidden` (008 unchanged).
9. Evidence `path` values are relative to `repo_path` (may contain `/`).

### Normative — Version and concepts (US4)

10. When `framework/MANIFEST.json` version is readable, `deliverable.framework_version` MUST equal that version unless `options.framework_version` overrides.
11. When situation clearly names Phase 1 and/or a Dimension, and retrieval succeeds, `body.in_scope_concepts` MUST be non-empty **or** the generate result MUST include an explicit empty/abstain note for concepts.

### Normative — Applicability (US5)

12. Optional `body.applicability` array of `{scope, status, reason, framework_refs?}`.
13. Status enum: `in_scope` | `unknown` | `out_of_scope`.
14. When Dim 12 / Phase 5 is `out_of_scope` due to local-only evidence/situation, generate MUST NOT emit packaging→Dim 12 gaps.

### Docs (US6)

15. Operator docs MUST state: evidence depth ≤ 2 allowlist; covered ≠ framework context; missing packaging ≠ Dim 12; local-only may be N/A for Dim 12 / Phase 5.

## Allowlist basenames (unchanged set; depth expanded)

Same basenames as 008 contract (README*, manifests, primary configs, Dockerfile, compose*.y*ml). Matching is case-insensitive on the **basename** at each allowed depth.

## Non-goals (contract)

- No new MCP tool.
- No full-tree ingest into Chroma.
- No requirement to invent Dim 12 findings when evidence is silent (unknown/abstain is success).
- No Claude/Cursor permission-UI icon changes.

# Data Model: Repo-grounded assessment (008)

Extends `006` GapAnalysis / `005` SkillEntry. Package map: prefer `assistant/src/lemo/domain/deliverables/` + new `application/repo_evidence/`.

## RepoPathOption

| Field | Type | Required | Notes |
|-------|------|----------|-------|
| path | string | yes | Absolute filesystem path |
| resolved | string | yes | After `resolve()` |
| readable | bool | yes | Directory exists and is readable |

**Validation**: absolute; is_dir; resolve succeeds; optional allowlist-root check later.

## RemoteRepoRefuse

| Field | Type | Required | Notes |
|-------|------|----------|-------|
| code | string | yes | `remote_repo_url_without_path` |
| message | string | yes | Human next step (clone + pass `repo_path`) |
| detected_url | string \| null | no | First matched locator if any |
| type | string | no | Echo requested deliverable type |

Emitted instead of `{deliverable, paths}` — **no INDEX append**.

## LocalEvidenceRef

| Field | Type | Required | Notes |
|-------|------|----------|-------|
| path | string | yes | Path relative to `repo_path` (POSIX-style) |
| absolute_path | string | no | May be omitted/redacted on confidential MCP |
| kind | string | yes | e.g. `readme` \| `manifest` \| `config` \| `other` |
| excerpt | string | no | Short text (truncated); never secrets by heuristic scrub if present |
| note | string | no | Why included |

## RepoEvidenceBundle

| Field | Type | Required | Notes |
|-------|------|----------|-------|
| repo_path | string | yes | Resolved root |
| files_considered | string[] | yes | Allowlist patterns checked |
| evidence | LocalEvidenceRef[] | yes | May be empty if no allowlisted files found |
| errors | string[] | no | Non-fatal read errors |

## GapAnalysisReport (additive)

Existing `006` schema fields remain required. **Additive optional**:

| Field | Type | Required | Notes |
|-------|------|----------|-------|
| body.local_evidence | LocalEvidenceRef[] | no | Present when `repo_path` used |
| body.repo_path | string | no | Resolved path label for the report |

If schema must stay strict `additionalProperties: false`, extend `body.properties` via schema bump (still type `gap_analysis`).

## Refuse codes (008)

| code | When |
|------|------|
| `remote_repo_url_without_path` | Remote URL detected; no usable local `repo_path` |
| `repo_path_missing` | `repo_path` set but missing / not a directory |
| `repo_path_forbidden` | Symlink escape / outside allowlist roots (when enforced) |

(Existing `unsupported_type` / capability refuses unchanged.)

## SkillEntry (additive catalogue row)

New curated row (see research R8): `skill-codebase-current-state` — same SkillEntry shape as 005; `framework_refs` non-empty mandatory.

## Relationships

```text
generate_deliverable
  ├─(URL & !repo_path)→ RemoteRepoRefuse
  └─(repo_path?)→ RepoEvidenceBundle ─┐
                                      ├→ GapAnalysisReport.body.local_evidence
framework retrieval (unchanged) ──────┘→ GapAnalysisReport.sources / covered / gaps
```

# Data Model: Packaging / Ops / QA (007)

**Post-clarify 2026-11-27** · Entities for install, local-mod, diagnostics, eval.

## ReleaseManifest

Pinned upstream snapshot used for local-mod detection (clarify: content-hash; tags only).

| Field | Type | Notes |
|-------|------|-------|
| tag | string | GitHub release tag (authoritative consumer pin) |
| commit | string | Resolved commit SHA for tag |
| generated_at | string | ISO-8601 |
| entries | ManifestEntry[] | path → content_hash (e.g. sha256) |

### ManifestEntry

| Field | Type | Notes |
|-------|------|-------|
| path | string | Relative under framework root |
| content_hash | string | Canonical hash of file bytes |

## InstallationRecord

| Field | Type | Notes |
|-------|------|-------|
| app_version | string | Lemo app version |
| framework_path | string | Configured RO root |
| framework_tag | string | Pinned release tag |
| framework_commit | string | Resolved commit |
| runtime | enum | `docker` \| `native` |
| os | string | |
| arch | string | Recorded at smoke; not invented |
| last_update_check | string | ISO-8601 |
| local_mod_count | int | From inventory |
| cloud_disclosure_ack | bool | |

## LocalModification

| Field | Type | Notes |
|-------|------|-------|
| path | string | Relative framework path |
| change_type | enum | `modified` \| `added` \| `deleted` (rename → deleted+added or labelled if detected) |
| content_hash_local | string? | Present for modified/added |
| content_hash_upstream | string? | Present for modified/deleted vs manifest |

**Rule:** Computed by comparing local tree to `ReleaseManifest` for the pinned tag — **not** via `git status`.

## DiagnosticReport

Extends HealthReport (`004`) with:

| Field | Type | Notes |
|-------|------|-------|
| framework_tag | string | Pinned tag |
| framework_commit | string | |
| local_modifications | LocalModification[] | Content-hash inventory |
| config_paths | object | framework, data, outputs, logs |
| recent_errors | object[] | **Scrubbed** (no secrets) |
| eval_last_run | object? | id, at, passed |
| retention_policy | string | default `keep-until-user-deletes` |
| cloud_disclosure | string | Same text as health |

## UpdatePreview

| Field | Type | Notes |
|-------|------|-------|
| from_tag | string | Current pin |
| to_tag | string | Target release tag |
| modifications | LocalModification[] | Risks if overwrite |
| requires_confirmation | bool | Always true when mods or destructive replace |
| backup_suggested | bool | Default true when mods present |

## EvalCase

| Field | Type | Notes |
|-------|------|-------|
| id | string | |
| kind | enum | `retrieval` \| `grounding` \| `abstain` \| `deliverable` \| `security` |
| input | object | |
| expect | object | |
| tags | string[] | |

## EvalRun

| Field | Type | Notes |
|-------|------|-------|
| id | string | |
| started_at / finished_at | string | |
| results | object[] | case_id, passed, detail |
| app_version | string | |
| framework_tag / framework_commit | string | |
| ship_gate | bool | True when run is the release gate suite |

**Ship rule (clarify):** Pytest seeded EvalCases green ⇒ SC-003; human inferred-edge review not required.

## OutputsIndexEntry (MCP view)

Extends `006` INDEX entry for MCP resource presentation:

| Field | MCP when `sensitivity=confidential` |
|-------|-------------------------------------|
| id, type, sensitivity | Visible |
| title, path_json, path_md, body | **Omitted / redacted** |

Local disk files under `assistant/outputs/` remain full fidelity.

## Config (security)

| Key | Default |
|-----|---------|
| framework_allowlist | configured root only |
| framework_writable | false |
| output_dir | `assistant/outputs` |
| data_dir | `assistant/data` |
| log_scrub_secrets | true |
| local_llm_required | false |
| update_channel | `release_tags` |
| desktop_mcp_registration | `document_only` |
| confidential_mcp_policy | `redact` |

## Docs artifacts

`install.md`, `mcp-capability-catalogue.md`, security notes, capability-matrix / skills docs (005/006), evaluation README.

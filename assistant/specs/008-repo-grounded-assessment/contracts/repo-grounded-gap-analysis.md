# Contract: Repo-grounded gap analysis (008)

Extends [`../../006-capabilities-deliverables/contracts/deliverables-jsonschema.md`](../../006-capabilities-deliverables/contracts/deliverables-jsonschema.md).

## MCP tool — `generate_deliverable` (additive options)

**Input**

```json
{
  "type": "gap_analysis",
  "situation": "string",
  "options": {
    "repo_path": "/absolute/path/to/checkout",
    "repo_url": "optional explicit URL (triggers same detection)",
    "top_k": 8
  }
}
```

**Normative**

1. If a remote repo locator is detected in `situation` and/or `options.repo_url` / URL-shaped options **and** `options.repo_path` is absent or unusable → return refuse:

```json
{
  "code": "remote_repo_url_without_path",
  "type": "gap_analysis",
  "message": "Clone or open a local checkout and pass options.repo_path (absolute directory). Remote GitHub/GitLab URLs are not fetched in v1.",
  "detected_url": "https://github.com/org/repo"
}
```

2. Do **not** append `assistant/outputs/INDEX.json` on refuse.
3. If `repo_path` is present and valid → read only allowlisted relative paths under the resolved directory; never write under that tree or under `framework/`.
4. Successful deliverable MUST keep framework `sources` framework-only; local files appear under `body.local_evidence` (schema-extended).
5. If `repo_path` is set but not a directory → `repo_path_missing` refuse.
6. Symlink escape outside resolved root → `repo_path_forbidden`.
7. URL + valid `repo_path` together → **do not** refuse solely due to URL; use local path.

## Allowlisted relative paths (v1)

> **009 supersession:** Allowlisted basenames may be read at relative depth 0..2 — see `specs/009-gap-evidence-fidelity/contracts/gap-evidence-fidelity.md`.

Match case-insensitive basename / known config names at **repo root only** (no deep walk):

- `README`, `README.md`, `README.MD`, `Readme.md`
- `package.json`, `pyproject.toml`, `Cargo.toml`, `go.mod`, `composer.json`
- `nuxt.config.ts`, `nuxt.config.js`, `nuxt.config.mjs`
- `next.config.js`, `next.config.mjs`, `next.config.ts`
- `Dockerfile`, `docker-compose.yml`, `docker-compose.yaml`, `compose.yml`, `compose.yaml`

Reading a missing allowlisted name is a no-op (skip), not an error.

## `skills_discover` (US3)

Curated skill `skill-codebase-current-state` MUST load with non-empty `framework_refs`. Situations SHOULD include phrases such as “assess codebase”, “product current state”, “local repo readiness”.

## Docs contract (US4)

Operator docs MUST show:

1. Example `options.repo_path` absolute path + situation asking for `gap_analysis`.
2. Statement that bare GitHub URLs without local path are refused.

## Error codes

| code | HTTP/MCP | When |
|------|----------|------|
| `remote_repo_url_without_path` | tool result | US1 |
| `repo_path_missing` | tool result | US2 |
| `repo_path_forbidden` | tool result | US2 path safety |
| existing 006 codes | unchanged | |

## Non-goals (contract)

- No MCP tool that clones remotes (US6).
- No automatic Desktop/Cursor mcp.json rewrite.
- No indexing of customer repos into the framework Chroma collection.

# Research: Packaging, Security, Diagnostics, QA (007)

**Date**: 2026-11-27 (post-clarify)  
**Design:** `assistant/base.md` §13–§18 · **Spec:** [spec.md](./spec.md)

## Locked (pre-clarify)

- Docker/Compose preferred; **first-class non-Docker**
- Win / macOS / Linux; least privilege; Anthropic cloud disclosed
- **15.6** local LLM **not required** for v1
- Retention default: keep until user deletes
- Eval suite required; MCP catalogue must match live registry

## Clarify locks (2026-11-27)

### 1. Consumer update channel (13.1–13.2)

- **Decision:** GitHub **release tags only** (semver / Releases); consumers pin a tag/commit. Branches are for contributors, not the default update path.
- **Rationale:** Predictable diffs for content-hash inventory; testable SC-005; avoids floating `main` surprises.
- **Alternatives considered:** Tags or branches (B); tags + optional track-branch tip (C) — rejected for v1 consumer path.

### 2. Local-mod detection (13.3 / 16.3)

- **Decision:** **Content-hash inventory** vs pinned release manifest (path + hash → modified/added/deleted). Git worktree **not** required at runtime.
- **Rationale:** Users may install from release archives; git-only would fail common installs.
- **Alternatives considered:** Git-only (A); hybrid git+hash (C) — deferred complexity; hash is sufficient for v1.

### 3. Claude Desktop MCP registration (14.7)

- **Decision:** **Document-only** — `docs/install.md` publishes the stdio snippet; installers never write Desktop config.
- **Rationale:** Avoid silent overwrite of user Desktop settings; OS/path variance is high.
- **Alternatives considered:** Optional helper flag (B); auto-register on detect (C) — out of scope v1.

### 4. Confidential deliverables on MCP (15.7)

- **Decision:** **Redacted on MCP** — confidential entries expose id/type/sensitivity only; no paths or content bodies via MCP resources/tools listings.
- **Rationale:** Aligns with base.md “do not expose confidential deliverables broadly through MCP”; local disk remains authoritative for full files.
- **Alternatives considered:** Hide entirely from INDEX (A); full MCP access relying on FS ACLs (C).

### 5. Eval ship gate (17.4 / 17.8)

- **Decision:** **Pytest seeded suite** is the v1 ship gate; human review of inferred edges is optional / not required.
- **Rationale:** Matches `005` “no maintainer gate v1”; keeps SC-003 automated and CI-friendly.
- **Alternatives considered:** Pytest + mandatory human spot-check (B); pytest + numeric pass-rate thresholds (C) — thresholds may return later without blocking.

## Install matrix (§14) — provisional until smoke

| OS | Docker | Non-Docker |
|----|--------|------------|
| macOS 13+ | Compose | `uv`/`venv` + `scripts/install-macos.sh` |
| Ubuntu 22.04+/Debian | Compose | `scripts/install-linux.sh` |
| Windows 10/11 | Compose (WSL2 preferred) | `scripts/install-windows.ps1` |

Exact minors: record in `docs/install.md` from real smoke — do not invent.

## Security (§15) — defaults

| Topic | Default |
|-------|---------|
| Framework path | RO allowlist |
| Outputs/data | user-owned under `assistant/` |
| Secrets | env only; never log |
| Confidential MCP | redacted metadata only |
| **15.6 Local LLM** | **Not required**; disclose Anthropic cloud |
| Retention (15.5) | Keep until user deletes |

## Diagnostics / updates (§13, §16)

- DiagnosticReport = HealthReport + pinned tag/commit + content-hash LocalModification[] + config paths + scrubbed recent_errors
- Update preview: load release manifest for chosen tag → inventory local tree → list diffs → confirm → optional backup → apply → never silent

## Eval (§17)

Minimum kinds: retrieval, grounding, abstain (OOD + general-ask), deliverable (schema + refuse), security (framework write-deny). Ship when pytest green.

## Docs (§18)

`install.md` (Docker + native + Desktop snippet + OS matrix + 15.6), `mcp-capability-catalogue.md`, security notes, existing catalogue/skills/capability-matrix docs.

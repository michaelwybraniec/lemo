# Feature Specification: Packaging, Security, Diagnostics, QA

**Feature Branch**: `007-packaging-ops-qa`  
**Status**: **Excellent define** (2026-11-27; clarify session complete) — ship via AWP after `006`  
**Chronology**: Delivery Phase **6**

**Design**: [`design-source/base.md`](./design-source/base.md) · [`research.md`](./research.md) · [`contracts/install-and-security.md`](./contracts/install-and-security.md)  
**Program**: [`../001-lemo-full-product/spec.md`](../001-lemo-full-product/spec.md)

## Clarifications

### Session 2026-11-27

- Q: For consumer updates of the framework content, what should be the authoritative update channel? → A: Release **tags only** (semver / GitHub Releases); consumers pin a tag; branches are for contributors, not the default update path
- Q: How should Lemo detect local modifications under `framework/` for diagnostics and update preview? → A: **Content-hash inventory** vs pinned release manifest (path + hash; classify modified/added/deleted); git not required at runtime
- Q: How should Claude Desktop MCP configuration be registered for end users? → A: **Document-only** — copy/paste stdio snippet in `install.md`; installers must not write Claude Desktop config
- Q: How should confidential deliverables be exposed through MCP for agents? → A: **Redacted on MCP** — confidential entries list id/type/sensitivity only; no paths or content bodies via MCP resources
- Q: What is the v1 ship gate for the evaluation suite? → A: **Pytest seeded suite** is the ship gate; human review of inferred edges optional / not required for v1

## User Scenarios & Testing

### User Story 1 — Install via Docker or native runtime (P1)

Operator installs on Win/macOS/Linux using Docker/Compose (preferred) **or** first-class non-Docker scripts/docs when Docker is blocked.

**Acceptance Scenarios**:

1. **Given** Docker available, **When** compose up with mounts, **Then** data/outputs persist on host; framework mounted RO.
2. **Given** Docker unavailable, **When** following `docs/install.md` native path, **Then** MCP server starts without Docker.
3. **Given** either path, **When** health runs, **Then** cloud disclosure is visible.
4. **Given** install docs, **When** configuring Claude Desktop, **Then** user pastes the documented MCP stdio snippet (no auto-write of Desktop config).

### User Story 2 — Secure defaults + diagnostics + local-mod safe updates (P1)

Allowlist/RO framework; secret/log hygiene; DiagnosticReport; detect local mods; never silent-overwrite.

**Acceptance Scenarios**:

1. **Given** default config, **When** tools run, **Then** framework writes are denied.
2. **Given** secrets in env, **When** logs/diagnostics emitted, **Then** secrets are absent.
3. **Given** local framework mods and a chosen **release tag**, **When** update preview runs, **Then** mods are listed vs that tag and overwrite requires confirmation.
4. **Given** diagnostics, **When** read, **Then** app/framework versions (incl. pinned tag/commit) + local-mod visibility present.

### User Story 3 — Evaluation suite + aligned docs (P1)

Expand eval for retrieval/grounding/abstain/deliverables; MCP capability catalogue matches live server; OS matrix recorded; **15.6 local LLM not required v1**.

**Acceptance Scenarios**:

1. **Given** eval suite, **When** pytest runs, **Then** seeded cases pass including negatives — this is the **v1 ship gate** (no mandatory human review of inferred edges).
2. **Given** live MCP tools, **When** catalogue docs read, **Then** they match.
3. **Given** install.md, **When** read, **Then** OS smoke matrix + 15.6 + cloud disclosure are present.

### Edge Cases

- WSL2 on Windows preferred for Docker; native ps1 documented.
- Index rebuild after framework update.
- Confidential assessment sensitivity in listings: MCP shows redacted metadata only (no paths/content).
- Framework path without `.git`: content-hash inventory still reports local mods vs pinned tag manifest.

## Requirements

### Program FRs

**FR-036–FR-041**, non-Docker clarification, **FR-009**, **FR-042–FR-044**.

### Phase FRs

- **FR-P6-001**: Docker preferred + first-class non-Docker.
- **FR-P6-002**: Win/macOS/Linux; record tested matrix; Claude Desktop MCP registration is **document-only** (no installer mutation of Desktop config).
- **FR-P6-003**: Least privilege; RO framework; no secret logging; MCP listings **redact** `sensitivity=confidential` (id/type/sensitivity only; no paths/content).
- **FR-P6-004**: Diagnostics extend health with local-mod + versions; local mods detected via **content-hash inventory** vs pinned release manifest (not git-required).
- **FR-P6-005**: User-chosen updates from **GitHub release tags only** (pin tag/commit); no silent overwrite; branches not a consumer update channel.
- **FR-P6-006**: Eval suite regression (pytest seeded cases = ship gate); docs first-class; human inferred-edge review not required for v1.
- **FR-P6-007**: Local LLM not required v1 (15.6); disclose Anthropic cloud.
- **FR-P6-008**: Tick `base.md` §20 only with evidence; update OPEN-QUESTIONS 13–18.

## Success Criteria

- **SC-001**: Docker and native paths documented; at least one path smoke-tested per contributing OS note.
- **SC-002**: Diagnostics include version + local-mod visibility.
- **SC-003**: Eval suite green for seeded cases including abstain negatives (pytest gate; no mandatory human inferred-edge review).
- **SC-004**: Capability catalogue aligned; no framework/presentation writes; confidential exports redacted on MCP listings.
- **SC-005**: Update flow non-destructive by default; compares against a pinned release tag (not a floating branch tip).

## Key Entities

InstallationRecord, LocalModification, DiagnosticReport, EvalCase, EvalRun — [`data-model.md`](./data-model.md).

## Dependencies

- **Requires:** `006` capabilities/deliverables for full eval surface.
- **Closes:** Phase 6 / packaging track for v1 productisation.

## Traceability

| base.md | This feature |
|---------|----------------|
| §13 versioning | update + local-mod |
| §14 install | Docker + non-Docker |
| §15 security | allowlist, secrets, 15.6 |
| §16 diagnostics | full report |
| §17 QA | eval suite |
| §18 docs | install + catalogues |
| FR-036–041 | program FRs |

## Assumptions

- Local LLM not required v1; Anthropic cloud disclosed.
- Retention default: keep until user deletes.
- OS matrix recorded from actual smoke notes, not invented versions.
- Framework consumer updates: GitHub Releases / semver tags only; contributor branch workflows are documented separately if at all.
- LocalModification detection: content hashes vs release manifest; runtime must not require a git worktree.
- Claude Desktop: user-edited MCP config from docs; helpers that auto-write Desktop settings are out of scope for v1.
- Confidential deliverables remain readable on local disk under `assistant/outputs/`; MCP must not broadcast paths or bodies for them.
- Eval v1: automated seeded suite only; optional human spot-checks may be documented later without blocking ship.

## Out of scope

Mandatory air-gapped local LLM; reorganising framework; maintainer gate for inferred edges; automatic Claude Desktop config registration.

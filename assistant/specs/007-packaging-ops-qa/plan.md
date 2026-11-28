# Implementation Plan: Packaging, Security, Diagnostics, QA

**Branch**: `007-packaging-ops-qa` | **Date**: 2026-11-27 | **Spec**: [spec.md](./spec.md)

**Canonical design:** [`../../../base.md`](../../../base.md) (`assistant/base.md`)  
**Program:** [`../001-lemo-full-product/`](../001-lemo-full-product/) · **OQ:** [`../OPEN-QUESTIONS.md`](../OPEN-QUESTIONS.md) · **Chronology:** [`../SPECS.md`](../SPECS.md)  
**Execution:** Speckit defines; AWP ships (`7.1`–`7.5`; parent `7.0`).  
**Depends on:** `006-capabilities-deliverables` (**shipped**)  
**Design sections:** §13–§18 · **FRs:** FR-036–FR-041, FR-009, FR-042–FR-044 · **Clarify:** session 2026-11-27 (5 locks)

## Summary

Productise Lemo for Win/macOS/Linux: Docker/Compose preferred + first-class native runtime; least-privilege RO framework; secret-scrubbed diagnostics; **content-hash** local-mod detection vs **pinned release tags**; document-only Claude Desktop MCP config; confidential exports **redacted on MCP**; pytest seeded eval as the **v1 ship gate**.

## Technical Context

**Language/Version**: Python 3.11+; Bash (macOS/Linux) + PowerShell (Windows) install scripts  
**Primary Dependencies**: Existing `lemo` hex + MCP stdio (004–006); Docker/Compose; pytest (+ cov gate)  
**Storage**:  
- Host mounts: `assistant/data/`, `assistant/outputs/`, logs (outside replaceable container)  
- Release manifest: content hashes for pinned framework tag (for LocalModification)  
- App SQLite: optional InstallationRecord / EvalRun meta (files remain canonical for exports)  
**Testing**: pytest; evaluation fixtures (retrieval/grounding/abstain/deliverable/security); Docker compose config dry-run; RO path attest; confidential MCP redaction tests  
**Target Platform**: Win/macOS/Linux; Claude Desktop stdio (user-pasted config)  
**Project Type**: Hexagonal modular monolith under `assistant/src/lemo/` + `assistant/docker/` + `assistant/scripts/`  
**Constraints**: assistant-only writes; framework RO; presentation untouched; no invent; no auto Desktop config write; no silent framework overwrite; tags-only consumer updates  
**Deferred**: Exact OS minor versions (record at smoke); optional TTL retention; air-gapped local LLM; auto Desktop registration; human inferred-edge review; branch-tip consumer updates

## Constitution Check

| Gate | Pre-design | Post-design |
|------|------------|-------------|
| Assistant-scoped paths | PASS | PASS — docker/, scripts/, docs/, lemo/, tests/ under `assistant/` |
| Framework/presentation isolation | PASS | PASS — RO mounts; write-deny tests; update never clobbers without confirm |
| Framework authority / abstain | PASS | PASS — eval includes abstain negatives; no invent |
| Hexagonal modular monolith | PASS | PASS — diagnostics/update/local-mod as application services + mcp adapter |
| Speckit define / AWP ship | PASS | PASS — AWP `7.1`–`7.5` |

## Project Structure

### Documentation (this feature)

```text
specs/007-packaging-ops-qa/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/install-and-security.md
├── checklists/requirements.md
├── design-source/
├── spec.md
└── tasks.md
```

### Source / deliverables (at ship)

```text
assistant/
  docker/
    Dockerfile
    compose.yaml                 # data/outputs/logs mounts; framework RO
  scripts/
    install-macos.sh
    install-linux.sh
    install-windows.ps1
  docs/
    install.md                   # Docker + native; OS matrix; Desktop snippet; 15.6
    mcp-capability-catalogue.md  # live registry match (+ diagnostics tool if added)
    security.md                  # allowlist, scrubbing, confidential MCP redaction
  src/lemo/
    application/diagnostics/     # DiagnosticReport = Health + local-mod + versions
    application/updates/         # tag pin, preview vs content-hash inventory
    domain/ops/                  # InstallationRecord, LocalModification, ReleaseManifest
    adapters/mcp_stdio/          # diagnostics tool; INDEX redaction for confidential
  data/releases/                 # optional: pinned tag manifests (hashes)
  tests/evaluation/              # expand seeded cases
  tests/security/                # framework write-deny; confidential redaction
```

## Complexity Tracking

None unjustified. Content-hash inventory (vs git) and tags-only updates are intentional clarify locks to keep consumer installs simple.

## Approach (post-clarify)

1. Confirm `006` shipped; scaffold `docker/`, `scripts/`, `docs/install.md` (+ security notes).
2. Docker/Compose with host mounts; framework volume **RO**; native install scripts first-class.
3. Security defaults: allowlist RO framework; log scrub; MCP INDEX/list redacts confidential.
4. Diagnostics service + MCP surface: versions, pinned tag, content-hash local mods.
5. Update preview: compare tree to **pinned release tag** manifest; confirm before overwrite; optional backup.
6. Expand eval suite (pytest ship gate); align MCP catalogue; record OS smoke matrix + 15.6.
7. OPEN-QUESTIONS 13–18 + §20 ticks with evidence; handoff close Phase 6 / program.

## Speckit ↔ AWP map

| Speckit | AWP |
|---------|-----|
| T001–T003 | define |
| T004–T008, T010–T012 | **7.1** |
| T020–T024 | **7.2** |
| T030–T038 | **7.3** |
| T040–T045 | **7.4** |
| T050–T056 | **7.5** |
| Parent | **7.0** |

## Ship gates

- [ ] Docker + native documented/runnable; Desktop snippet document-only
- [ ] Diagnostics: versions + content-hash local-mod vs pinned tag
- [ ] Eval pytest green (seeded + abstain + security); no mandatory human inferred review
- [ ] Confidential redacted on MCP; no silent overwrite; no framework/presentation writes

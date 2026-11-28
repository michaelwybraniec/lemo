# Contract: Install, security, diagnostics, QA (007)

**Post-clarify 2026-11-27** · Normative for AWP `7.1`–`7.5`.

## Artifacts

| Artifact | Requirement |
|----------|-------------|
| `assistant/docker/Dockerfile` | App + deps; non-root where practical |
| `assistant/docker/compose.yaml` | Mounts: data, outputs, logs; **framework RO** |
| `scripts/install-macos.sh` | Native path |
| `scripts/install-linux.sh` | Native path |
| `scripts/install-windows.ps1` | Native path (+ WSL2 notes) |
| `docs/install.md` | Docker + native; OS matrix; **Desktop MCP snippet**; 15.6; cloud disclosure |
| `docs/mcp-capability-catalogue.md` | Matches live `TOOL_REGISTRY` / health `catalogue_match` |
| `docs/security.md` (or section in install) | Allowlist, scrubbing, confidential redaction |
| MCP `diagnostics` (or extended `health`) | DiagnosticReport JSON |
| Release manifest store | Tag → path/hash inventory for local-mod |
| `tests/evaluation/` | Seeded cases green (ship gate) |
| `tests/security/` | Framework write-deny; confidential MCP redaction |

## Update channel (clarify)

1. Consumer updates pin a **GitHub release tag** only.
2. Preview diffs local tree against that tag’s **content-hash manifest**.
3. Never silent-overwrite; confirmation required; optional backup when mods exist.
4. Branch tips are not a supported consumer update channel.

## Security rules (normative)

1. Default: no write to `framework/` or `presentation/`.
2. Logs/diagnostics scrub secrets (API keys, tokens).
3. MCP listings for `sensitivity=confidential`: **id / type / sensitivity only** (no paths/content).
4. Claude Desktop MCP: **document-only** registration — installers must not mutate Desktop config.
5. `local_llm_required` defaults false; document Anthropic cloud.
6. Local-mod detection must work **without** a `.git` directory.

## Eval minimum (ship gate = pytest)

| Suite | Cases |
|-------|-------|
| retrieval | known practice hit |
| grounding | covered/partial |
| abstain | OOD + general-ask |
| deliverable | schema valid + refuse unsupported |
| security | attempt write to framework fails; confidential redaction |

Human review of inferred catalogue edges is **not** required for v1 ship.

## Forbidden

Docker-only product; silent clobber; aspirational MCP docs; auto Desktop config write; ticking §20 without evidence; inventing OS smoke versions; requiring git for local-mod detection.

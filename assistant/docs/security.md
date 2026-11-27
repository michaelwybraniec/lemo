# Lemo security notes (v1)

**Design:** `assistant/base.md` §15 · Speckit `007` · Clarify 2026-11-27

## Defaults

| Control | Behaviour |
|---------|-----------|
| Framework path | Read-only allowlist; writes refused |
| `presentation/` | Untouched / out of scope |
| Outputs / data | Under `assistant/` (or configured non-framework dirs) |
| Secrets | Env only; logs/diagnostics scrub tokens/keys |
| Local LLM (15.6) | **Not required**; Anthropic cloud disclosed |
| Retention | Keep until user deletes |

## Confidential deliverables on MCP

`sensitivity=confidential` entries on MCP listings (`lemo://outputs/index`) expose **id / type / sensitivity only** — no paths or content. Full files remain on local disk under `assistant/outputs/`.

## Updates

Consumer channel = **GitHub release tags only**. Local mods = **content-hash inventory** vs pinned tag manifest (git not required). Never silent-overwrite.

## Claude Desktop

MCP registration is **document-only** — see `docs/install.md`. Installers never write Desktop config.

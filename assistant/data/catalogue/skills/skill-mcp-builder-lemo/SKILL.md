# MCP Builder process for Lemo server

**id:** `skill-mcp-builder-lemo`  
**Purpose:** Adapt Anthropic MCP Builder four phases (research → implement → review → eval) to changing Lemo's MCP surface without inventing framework doctrine.

## User Spec slice

Evolve Lemo MCP tools with research, implement, review, and read-only eval

## When to use

- add MCP tool to Lemo
- harden Lemo MCP server
- write MCP evaluations for Lemo
- mcp builder for lemo

## Steps

1. Research: study existing Lemo MCP catalogue and hex ports; balance API coverage vs workflow tools; name tools clearly
2. Implement: add tools only through application use cases / adapters; no domain imports of MCP SDK
3. Review: Inspector/stdio smoke, actionable errors, catalogue_match, no run_skill
4. Evaluate: write independent read-only verifiable Qs; do not mutate framework/

## Success

- **Outcome:** Tool plan + hex-aligned implementation notes + Inspector/review checklist + ≥1 read-only eval case
- **Trajectory:** Research interface → implement via ports/adapters → review quality → independent read-only eval

## Recovery

- **Request invents framework doctrine** → Abstain; cite only framework + assistant docs
- **Propose run_skill mega-tool** → Refuse; skills stay playbooks (ADR-0008)

## Tools

- **Required:** (none — offline-valid)
- **Optional:** search_framework, explain_topic, capability_list, diagnostics, health
- **Forbidden:** (none)

## Framework refs

- `part-04-ai-agent-strategy/09-standard-agent-definition.md`
- `part-09-external-frameworks/foundations-and-credits.md`

_Compiled from curated `skills.json`. Do not invent framework doctrine._

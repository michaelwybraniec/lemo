# ADR-0007 — Lemo Client surface (localhost HTTP + SPA)

**Status:** Accepted  
**Date:** 2026-11-28  
**Spec:** `specs/010-lemo-client-surface/` (US1–US41 shipped)

## Context

MCP stdio serves Cursor/Claude Desktop. Operators also need a Lemo-native workspace UI (panes, grounding chrome, Model/subscriptions). Browsers cannot speak MCP stdio.

## Decision

1. Inbound adapter `adapters/http_local/` — **127.0.0.1 only**.
2. SPA under `assistant/client/public/` (primary ship path); optional Vite/React under `client/` for future; design system border-first pure white.
3. Conversation / sessions in application layer; reuse existing use cases; MCP unchanged.
4. LLM lanes: Cursor host/handoff · API BYOK profiles · local — pasteable config; no cookie SSO; outbound LLM may be deferred stub with egress audit.
5. Console script `lemo-client`.

## Consequences

- Optional extra `lemo[client]` (starlette/uvicorn).
- Dual entry: `lemo-mcp` and `lemo-client`.
- See `docs/architecture/client.md`.

# Contract: Lemo Client Surface (010)

**Date**: 2026-11-28 · **Spec**: [../spec.md](../spec.md) · **Data model**: [../data-model.md](../data-model.md)

Localhost HTTP API + UI presentation contract. **Not** a public API. Default base URL: `http://127.0.0.1:<port>`.

MCP stdio tool contracts remain authoritative for agent hosts; this contract is for the Lemo Client only. Shared behaviour (grounding, refuse, repo_path) MUST stay consistent with MCP.

## A. Transport & security

| Rule | Requirement |
|------|-------------|
| Bind | `127.0.0.1` only by default |
| Auth | None (single operator) |
| CORS | Local client origin only |
| Writes | Never `framework/`, `presentation/`, or assessed `repo_path` tree |
| Errors | Structured `{code, message, details?}` — no stack traces as primary UX |

## B. HTTP resources (logical)

Exact paths may use a `/v1` prefix at implementation; names below are the contract.

### Health / trust

| Method | Resource | Behaviour |
|--------|----------|-----------|
| GET | `/health` | HealthReport subset + connectivity ok |
| GET | `/diagnostics` | Diagnostics (scrubbed) for trust strip |
| GET | `/disclosure` | Static cloud-model disclosure copy + whether LLM configured |
| GET | `/settings/llm/presets` | Curated provider preset catalogue (+ templates) |
| GET | `/settings/llm/profiles` | List profiles (**no** raw secrets; key_present) |
| POST | `/settings/llm/profiles` | Create named profile |
| PUT | `/settings/llm/profiles/{id}` | Update profile fields / secret |
| DELETE | `/settings/llm/profiles/{id}` | Delete profile |
| PUT | `/settings/llm/lane` | Set lane: `cursor_host` \| `api_profile` \| `local_profile` \| `none` |
| PUT | `/settings/llm/active` | Set active profile id or none (API/local lanes) |
| POST | `/settings/llm/profiles/{id}/test` | Connection test; never echo key |
| GET | `/settings/llm/templates/{preset}` | Copyable config template body |
| POST | `/settings/llm/paste` | Create/update profile from pasted config document |
| GET | `/settings/llm/profiles/{id}/export` | Export config (redacted default; include_secret=confirm) |
| GET | `/settings/llm/cursor/snippet` | Cursor MCP install snippet |
| POST | `/sessions/{id}/cursor-handoff` | Build Continue-in-Cursor packet for session |

### Sessions

| Method | Resource | Behaviour |
|--------|----------|-----------|
| POST | `/sessions` | Create session; optional initial situation / working_context_id |
| GET | `/sessions` | List recent (id, title, updated_at, scope_state) |
| GET | `/sessions/{id}` | Session + messages summary |
| GET | `/sessions/{id}/memory` | WorkingMemorySnapshot |
| GET | `/sessions/{id}/split` | EvidenceSplitView for latest turn/artefact |
| GET | `/sessions/{id}/unknowns` | Unknown items |
| POST | `/sessions/{id}/unknowns/{uid}` | Resolve/dismiss (`user_provided` + note, or dismiss) |
| GET | `/sessions/{id}/map` | OrientationMapState |
| POST | `/sessions/{id}/messages` | User turn → assistant turn (sync or accept SSE) |
| POST | `/sessions/{id}/scope` | Body `{action: accept\|narrow\|broaden\|propose, note?}` — `propose` = map/journey soft-confirm expand (FR-032), leaves `scope_state=proposed` |
| POST | `/sessions/{id}/presentation_level` | Set sticky level |
| POST | `/sessions/{id}/repo_path` | Bind/refuse local path |
| GET | `/sessions/{id}/events` | SSE progress for in-flight turn/generate |
| GET | `/sessions/{id}/agent_packet` | Agent packet for latest artefact or turn |
| GET | `/sessions/{id}/spine` | Capability / next-step spine |

### Working contexts & journeys

| Method | Resource | Behaviour |
|--------|----------|-----------|
| GET/POST | `/contexts` | List / create Working Context |
| GET/PATCH/DELETE | `/contexts/{id}` | Read / update / delete (exports retained) |
| POST | `/journeys/phase-01/start` | Start Phase 1 journey (new or existing session) |
| POST | `/sessions/{id}/journeys/advance` | Advance/exit journey step |

### Framework presentation (thin wrappers)

| Method | Resource | Maps to |
|--------|----------|---------|
| POST | `/explain` | ExplainService → GroundedAnswerView |
| POST | `/search` | search_framework |
| GET | `/catalogue` | catalogue_browse (+ filters) |
| GET | `/catalogue/{id}/related` | catalogue_get_related (inferred labelled) |
| POST | `/skills/discover` | skills_discover |

### Deliverables / outputs

| Method | Resource | Behaviour |
|--------|----------|-----------|
| GET | `/capabilities` | capability_list |
| POST | `/deliverables/generate` | generate_deliverable; GapAnalysis when enabled; refuse otherwise |
| POST | `/deliverables/validate` | validate_deliverable |
| GET | `/outputs` | INDEX-backed library |
| GET | `/outputs/{id}` | Metadata + markdown/json content for artefact pane |

## C. Turn protocol (conversation)

`POST /sessions/{id}/messages` body:

```json
{
  "text": "situation or follow-up",
  "presentation_level": "executive|practice|diagram|checklist|working_document|null"
}
```

Response (or final SSE event) MUST include:

```json
{
  "message": { "id": "...", "role": "assistant", "text": "..." },
  "scope_proposal": { "...": "ScopeProposal or null" },
  "grounded": { "...": "GroundedAnswerView or null" },
  "skills": [ "SkillSuggestion..." ],
  "artefact": { "...": "ArtefactRef or null" },
  "refuse": { "code": "...", "message": "..." }
}
```

**Rules**:
1. If grounded.status is `abstain`, `message.text` MUST NOT present general knowledge as framework-backed.
2. Raw tool/protocol dumps MUST NOT be the primary `message.text`.
3. Scope soft-confirm: first situation turns SHOULD populate `scope_proposal` before treating scope as accepted (US2).
4. GapAnalysis requests produce `artefact` on success or `refuse` on matrix deny / validation failure — never a fake success document.

## D. SSE events (progress)

| event | data |
|-------|------|
| `status` | `{phase, message}` e.g. retrieving / grounding / generating |
| `partial` | optional prose chunk (never overrides final grounded.status) |
| `final` | full turn payload as in §C |
| `error` | `{code, message}` |

## E. UI presentation contract (non-HTTP)

The SPA MUST provide these first-class surfaces (not only chat bubbles). **Chat-only is a contract failure.**

| Surface | Required content |
|---------|------------------|
| First viewport | Lemo brand, purpose line, situation input |
| Working memory strip | scope, coverage, evidence bind, framework version, presentation level, last artefact, context name |
| Presentation level control | All five levels; sticky; visible |
| Scope card | Areas + rationale + accept/narrow/broaden |
| Coverage chrome | covered \| partial \| abstain badge |
| Citations panel | path, heading, excerpt, official_or_local |
| Framework \| Product \| Unknown | Three-way separation; no framework-as-product-covered |
| Unknowns panel | open / user_provided / empty-state honesty |
| Orientation map | Dimensions 1–12 × Phases 1–7; highlight; no invented % scores |
| Artefact pane | GapAnalysis MD preview; Mermaid render or labelled fallback; open/export affordance |
| Agent packet | Copy structured packet; preserve abstain/refuse |
| Capability spine | enabled vs refuse; no fake docs |
| Guided journey UI | Phase 1 steps; exit preserves state |
| Working Context UI | create/select/edit/delete; inherit defaults on new session |
| Catalogue / skills | Browse, related (inferred label), discover list |
| Repo path control | Absolute path entry; remote-URL refuse messaging |
| History | Prior sessions |
| Outputs library | INDEX entries → artefact pane |
| Trust strip | health + disclosure |
| Canonical composition | Matches spec ASCII layout; SC-016 checklist |
| Passage viewer | Open citation → read-only framework section |
| Glossary tips | Grounded definition or not-in-glossary |
| Templates gallery | List + start working copy outside `framework/` |
| Evidence attachments | User-provided label; allowlist refuse |
| Artefact compare | Two gap artefacts in a Working Context |
| PDF/print export | Stakeholder form from same structured data |
| First-run setup | Checklist gates / degraded acknowledgment |
| Draft restore | Autosave + restore/discard on launch |
| Egress audit | Scrubbed cloud-use log in settings |
| Command palette | Keyboard open; enable/refuse respected |
| Skill invoke | Micro-flow from curated skill |
| Operator feedback | Thumbs ± why; local store + export |
| Journeys 1–7 | Full phase catalogue + shared engine |
| Packet import | Inbound handoff; refuse corrupt |
| Backup / restore | Archive under assistant paths; confirm overwrite |
| Ops | Reindex / update-check (007-safe) |
| Multi-product | Named local binds; labelled evidence |
| Confidential banner | Persistent; export confirm |
| Generate notify | In-app completion; optional OS notify |
| Find + pins | Artefact search; local pinboard |
| Unlocked deliverables | Artefact patterns when matrix enables |
| A11y baseline | Keyboard, focus, landmarks, contrast, names |
| Model / subscriptions | Three lanes: Cursor host/handoff · API profiles · local; paste/copy/export config; no cookie SSO |
| Design system | See [`design-system.md`](./design-system.md) — minimal white, border-first; all chrome uses tokens |

### Professional depth HTTP (logical)

| Method | Resource | Behaviour |
|--------|----------|-----------|
| GET | `/framework/passage` | Read-only passage by path/chunk id |
| GET | `/glossary/{term}` | Definition or not-found |
| GET | `/templates` | Framework templates list |
| POST | `/templates/{id}/start` | Create assistant-owned working copy |
| POST | `/sessions/{id}/attachments` | Attach user-provided evidence |
| GET | `/contexts/{id}/artefacts/compare` | Structured compare of two gap ids |
| POST | `/outputs/{id}/export.pdf` | PDF/print stakeholder export |
| GET | `/setup` | First-run checklist state |
| GET/POST | `/drafts` | Autosave upsert / restore list |
| GET | `/audit/egress` | Scrubbed egress log |
| POST | `/sessions/{id}/skills/{skill_id}/invoke` | Start skill micro-flow |
| POST | `/feedback` | Thumbs ± why |
| GET | `/feedback/export` | Export feedback JSON |
| GET | `/journeys` | Catalogue Phases 1–7 |
| POST | `/packets/import` | Import agent packet / handoff |
| POST | `/backup` | Create local backup archive |
| POST | `/backup/restore` | Restore with overwrite confirm |
| POST | `/ops/reindex` | Start reindex job |
| POST | `/ops/update-check` | Tags-only update check (007 semantics) |
| GET/POST | `/sessions/{id}/products` | List/add named product bindings |
| POST | `/outputs/{id}/confidential` | Toggle sensitivity / banner |
| GET | `/sessions/{id}/pins` | Pinned concepts |
| POST | `/sessions/{id}/pins` | Pin/unpin |
| GET | `/outputs/{id}/find` | Find-in-artefact query |

## F. Consistency with MCP

| Capability | MCP tool | Client MUST |
|------------|----------|-------------|
| Health | `health` | Same readiness semantics |
| Explain | `explain_topic` | Same coverage policy |
| Catalogue | `catalogue_*` | Inferred labelling |
| Skills | `skills_discover` | No fabricated skills |
| GapAnalysis | `generate_deliverable` | Same enable/refuse + repo_path rules |
| Outputs | `lemo://outputs/index` | Same INDEX discovery |

Regression gate: existing MCP stdio smoke remains green after client ship (SC-006).

## G. Out of contract

- Public internet exposure
- Multi-tenant auth / SSO
- Writing external PM systems
- Replacing MCP stdio
- Full-repo unbounded ingest

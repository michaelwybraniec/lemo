# Quickstart validation: Lemo Client Surface (010)

**Purpose**: Prove the client surface end-to-end after each user story ships.  
**Contracts**: [contracts/lemo-client-surface.md](./contracts/lemo-client-surface.md) · **Data**: [data-model.md](./data-model.md)

## Prerequisites

- Healthy local framework path (same as MCP install)
- Python 3.11+ venv with `lemo` installed (`assistant/`)
- Node.js 20+ for `assistant/client/` (dev) or a built SPA for prod serve
- Optional **Settings → Model / subscriptions**:
  - **Cursor allowance** lane (MCP snippet + Continue in Cursor — spend quota in Cursor)
  - **Any API key** profiles (presets + paste config)
  - **Local** (Ollama / LM Studio / compatible)
  - Structured flows work with lane `none`. No cookie SSO.
- Prefer `009` fidelity shipped before validating US4/US6 artefact honesty

## Cold start (SC-008)

```bash
cd assistant
source .venv/bin/activate   # or OS equivalent
# after ship: start client runtime (name locked in tasks / ADR)
lemo-client                 # serves localhost HTTP + SPA
```

Open the printed `http://127.0.0.1:<port>` URL.

**Expect**: First viewport shows Lemo brand + purpose + situation input (not a generic host chat). Trust strip shows connected when runtime is healthy.

## US1 — Shell + situation

1. With runtime **stopped**, open client → clear unreachable state + recovery hint.
2. Start runtime; submit a short situation (no role picker).
3. **Expect**: Readable assistant reply; no raw tool JSON as primary content.

## US2 — Scope confirm

1. Submit a situation that maps to a known Dimension/Phase.
2. **Expect**: Scope card with rationale + Accept / Narrow / Broaden.
3. Accept → subsequent turn treats scope as agreed.
4. Narrow → revised proposal without wiping the thread.

## US3 — Grounding chrome (SC-002)

Use a fixed ≥10-question set (covered / partial / uncovered + “give general advice”):

| Ask type | Expect |
|----------|--------|
| Covered framework topic | Badge **covered** + inspectable citations |
| Partial | Badge **partial** + named gaps |
| Uncovered / general advice | Badge **abstain**; no general-knowledge-as-framework |

## US4 — GapAnalysis artefact

1. Accept scope; request Gap Analysis.
2. **Expect**: Progress → artefact pane with MD preview; Mermaid rendered or labelled fallback; export path/open affordance.
3. Request a disabled deliverable type → structured refuse, no fake doc.
4. MCP stdio `generate_deliverable` still works (SC-006 smoke).

## US5 — Catalogue & skills

1. Open catalogue → browse → related shows **inferred** labels where applicable.
2. Discover skills from situation → ranked list with framework refs; apply one → scope can refine.

## US6 — Local assessment

1. Bind a valid absolute local `repo_path` (fixture mini_repo) → generate gap analysis.
2. Paste bare GitHub URL without path → UI refuse (`remote_repo_url_without_path` or equivalent).
3. Confirm no writes under fixture tree or `framework/`.

## US8 — Working memory

1. Accept scope + bind repo + explain → strip shows scope, coverage, evidence path, framework version.
2. Unbind / clear evidence → strip shows unbound explicitly.

## US12 — Presentation level

1. Toggle Executive → Working document on same scope → depth/format changes; control remains visible.

## US10 / US11 — Split + Unknowns

1. After local gap or partial explain → Framework / Product / Unknown columns distinct.
2. Unknowns panel lists gaps; answer one → `user_provided` label; never appears as framework citation.

## US9 — Orientation map

1. Scope Dimension 8 + Phase 1 → those regions highlighted.
2. Confirm **no** fabricated maturity percentages.

## US13 — Phase 1 journey

1. Start journey → complete steps through review (or refuse if matrix disables generate).
2. Exit mid-journey → free chat retains scope/evidence.

## US14 — Working Context

1. Create context with default repo_path → new session inherits → restart client → context still listed.
2. Delete context → prior outputs remain.

## US15 / US16 — Agent packet + spine

1. Copy agent packet → same deliverable id/paths as human artefact.
2. Spine shows GapAnalysis enabled; disabled types refuse without fabricating docs.

## US7 — Workspace chrome

1. Create two sessions → history resumes/inspects prior thread.
2. Outputs library opens a prior GapAnalysis into the artefact pane.
3. About/settings shows cloud disclosure.
4. Docs (`install.md`) mention **both** Lemo Client and MCP hosts.

## US17 — Composition lock (SC-016)

1. Mid-work main view shows chat **and** working memory **and** at least one of map / unknowns / split / artefact.
2. Chat-only layout fails ship checklist (SC-016).
3. Ship check: open http://127.0.0.1:8787/ — three columns + memory strip + trust footer must be co-visible without opening Settings.

## US41 — Design system (visual)

1. Tokens file / design-system doc present under `assistant/client/`.
2. First viewport: pure white, Lemo logo, locked font (not Inter/Roboto/Arial).
3. Panes: 1px borders; no multi-layer shadows; no glass nav.
4. Primary buttons: 6–8px radius (not pills); favicon = Lemo icon.
5. Fail if purple-gradient or heavy shadow default.

## US24 / US25 / US40 — First-run + autosave + BYOK

1. Fresh/unhealthy → setup checklist shows recovery; healthy → situation entry.
2. Type situation → restart → restore recovers text.
3. Settings → Model / subscriptions:
   - Lane **Cursor** → MCP snippet + Continue-in-Cursor handoff for a session (no Client SSO).
   - Lane **API** → Paste OpenRouter/Anthropic-style config → Test → Active → trust strip shows profile name.
   - Lane **Local** → Ollama profile → Test → Active.
4. Copy template → edit → Paste config round-trip; Export redacts secrets by default.
5. Confirm **no** ChatGPT.com / Claude.ai / Cursor cookie login.

## US18 / US19 / US20 — Viewer, glossary, templates

1. Open citation → passage viewer (RO).
2. Known glossary term → sourced tip; unknown → not-in-glossary.
3. Start from template → working copy under assistant paths; `framework/` clean.

## US21 / US22 / US23 — Attachments, compare, PDF

1. Attach notes → user-provided in Product/Unknown flows.
2. Two gap artefacts in one context → compare structured diff.
3. Export PDF/print → matches artefact id/title.

## US26–US29 — Audit, palette, skill invoke, feedback

1. LLM turn → scrubbed egress entry; no full prompt body by default.
2. Keyboard palette → generate gap or refuse.
3. Invoke curated skill → ≥1 grounded step; ungrounded skill refuses.
4. Thumbs + why → local store; export feedback file.

## US30–US39 — Upgrade residuals

1. Journey catalogue lists Phases 1–7; start Phase 4 → guided flow; exit keeps state.
2. Export packet → import into new session → refs restored; corrupt JSON refuses.
3. Backup → restore contexts; unconfirmed overwrite does nothing; archive has no `framework/`.
4. UI reindex updates health; local-mod update check does not silent-overwrite.
5. Two product binds → generate for A labels Product-shows to A.
6. Confidential artefact → banner; PDF confirm required.
7. Generate complete while unfocused → in-app completion state.
8. Find in artefact + pin concept → pin survives restart.
9. Disabled ActionPlan refuses; (test matrix) enabled type reuses artefact pane patterns.
10. Keyboard-only situation → scope → artefact; contrast/landmark checklist passes.

## Regression gates

| Gate | Command / check |
|------|-----------------|
| MCP smoke | Existing catalogue/stdio smoke still green |
| HTTP contract | pytest `tests/http_local/` |
| Conversation invariants | pytest `tests/conversation/` (abstain override forbidden) |
| Split / unknowns | fixtures assert Framework≠Product covered; unknowns populated |
| Brand (SC-007) | Manual: 5 reviewers, ≥4 identify Lemo with nav ignored |
| Composition (SC-016) | Checklist against canonical layout |
| Timed path (SC-001) | New operator walkthrough &lt; 5 minutes |

## Out of scope for this quickstart

- Public deploy / LAN bind
- Multi-user auth
- Replacing Claude Desktop / Cursor MCP setup
- Generating disabled deliverable types (ActionPlan/RACI) early

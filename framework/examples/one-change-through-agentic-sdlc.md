# Worked example — one change through Agentic SDLC

**Scenario (fictional):** Add “Export last 90 days of feedback as CSV” for project owners on the project settings page.

This walkthrough shows how [§7 Agentic SDLC](../part-03-engineering-operating-model/07-agentic-sdlc.md) and the [templates](../templates/README.md) fit together. Names and product details are illustrative.

## 0. Context

- Team already has Phase 3 standards and a promote gate.
- A “Delivery assistant” agent may draft code/tests under human review (Phase 4 pilot).
- Hexagonal boundaries: export is an application use-case; CSV is an adapter.

## 1. Requirements — User Spec

Fill [user-spec.md](../templates/user-spec.md):

| Field | Example content |
|-------|-----------------|
| Outcome | Project owners can export ≤90 days of feedback as CSV from Settings → Export |
| In | Authz for project owner; columns id, created_at, message, status; empty file OK |
| Out | Bulk email delivery; exports older than 90 days; admin impersonation |
| Acceptance | Owner sees download; non-owner 403; file opens in spreadsheet; p95 < 3s for 10k rows |
| Eval | Integration test + manual check on staging fixture |

**Gate:** Product + EM approve scope before agents code.

## 2. Design — constraints agents must follow

- Respect Dimension 7 boundaries (domain vs adapters).
- If the export path is new lasting architecture, open [ADR](../templates/architecture-decision-record.md) (e.g. “sync download vs async job”).
- Point the agent at coding/testing standards and this User Spec only (one PRIMARY outcome).

## 3. Build — one task at a time

Example slice order:

1. Failing acceptance test for owner CSV download  
2. Use-case + port  
3. CSV adapter  
4. HTTP handler + authz  
5. Docs / settings UI affordance  

Agent drafts; human reviews each slice (update → commit → next). No “one giant commit at the end.”

## 4. Test — first-class

- Automated: authz, empty dataset, large fixture, content-type  
- AI eval (if agent wrote parsing/mapping): schema of CSV headers matches Spec  
- Manual: staging project with known rows  

## 5. Promote — merge request + gate

Use [promote-gate-checklist.md](../templates/promote-gate-checklist.md):

- Spec criteria met; tests green; human review done  
- Security: export scoped to project; no PII columns beyond Spec  
- Rollback: feature flag or revert MR  
- Monitoring: error rate on export endpoint  

**Human sign-off** required before production.

## 6. Operate — observe

Watch for 1–2 weeks:

- Export error rate, latency, volume  
- Support tickets (“wrong columns”, timeouts)  
- Token/cost if agent-assisted follow-ups  

Feed the next change (e.g. async job if p95 breaks) — back to a new User Spec.

## 7. If something breaks

Use [blameless-postmortem.md](../templates/blameless-postmortem.md). Example learning: “CSV built in request thread; ADR now requires async above N rows.”

## Artifact trail (checklist)

- [ ] User Spec  
- [ ] ADR (if needed)  
- [ ] Agent definition referenced (if agent used)  
- [ ] Promote gate completed  
- [ ] Observability notes / follow-up Spec  

## What this proves

Agentic delivery **does not skip** classic phases. Templates make the gates concrete so speed does not erase judgment.

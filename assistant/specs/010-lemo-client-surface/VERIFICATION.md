# 010 verification vs spec (2026-11-28)

**Verdict:** **Engineering ship** — 010 P0 + first-paint + FR-032; depth gaps closed in **[`011`](../011-client-workspace-depth/VERIFICATION.md)** (engineering). Human **SC-003 / SC-007 / SC-009** remain open — kits only: [`brand-sc007-review.md`](../../docs/brand-sc007-review.md), [`usability-sc003-sc009-kit.md`](../../docs/usability-sc003-sc009-kit.md).

## Closed recently

| Item | Evidence |
|------|----------|
| Unknowns pollution | `unknowns_sanitize.py` — abstain uses reason + short situation; debris filtered on write + list; UI kind badges |
| Scope mega-cap | `infer_scope_areas` + `_cap_scope_areas` (≤3 dims, ≤2 phases); debris lines ignored |
| Map soft-confirm (FR-032) | Map → `action=propose` → Accept/Narrow/Broaden; does not auto-broaden |
| Attachments / backup / setup / find / pins / products / packet | `test_contracts_010.py` |
| First-viewport disclosure | `lemo-first-paint` until Send / Open workspace |
| SC-002 10-ask + SC-041 | `test_sc002_eval.py`, `test_sc041_design.py` |
| Browser SMOKE | Agent walkthrough + `smoke_client_010.py` |

## Closed via 011 (engineering)

| Former asterisk | 011 story | Evidence |
|-----------------|-----------|----------|
| Mid-workspace density | US1 | `lemo-workspace-secondary` collapsed details |
| Journey soft-confirm + Phases 2–7 chrome | US2 | `ScopeUnconfirmedError` / step titles |
| Skill micro-flow | US3 | `invoke_skill_microflow` + `steps_done` |
| Unknowns in-panel resolve | US4 | inline note; no `window.prompt` |
| Keyboard + motion | US5 | `docs/a11y-client.md` + reduced-motion CSS |
| Human kits published | US6 | brand + usability kits (**SC still open**) |

## Specs respect scorecard (honest)

| Bucket | Status |
|--------|--------|
| FR Respect | ~54 / 56 (remaining: full WCAG / timed human) |
| FR Gap closed (010) | FR-032 map soft-confirm |
| FR Gap closed (011) | FR-018 density, FR-024 resolve, FR-026/045 journeys, FR-043 skills, FR-054/056 motion |
| SC Met (auto/agent) | Majority of SC-002…041 scripted or smoke |
| SC Human-only (kits ready, **not Met**) | SC-003, SC-007 panel, SC-009 |
| SC Partial | SC-001 timed human, SC-039 full WCAG |

## Run

```bash
cd assistant && source .venv/bin/activate
PYTHONPATH=src python -m pytest tests/http_local/ tests/conversation/ -q --cov-fail-under=0
PYTHONPATH=src python scripts/smoke_client_010.py
lemo-client   # hard-refresh; New session for clean Unknowns
```

**Operator tip:** prior sessions may still show old polluted unknowns until New session (list hides debris) or Resolve/dismiss.

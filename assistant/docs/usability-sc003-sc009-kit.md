# Usability kit — SC-003 / SC-009 (human)

**Purpose**: Human reviewers score citation honesty and evidence-binding coverage.  
**Engineering does not mark SC-003 / SC-009 Met** — only completed human sheets do.

## Prep

1. Run `lemo-client` on a machine with a built framework index.  
2. Open workspace → Send a situation that should be **partially** covered (e.g. a Dimension + vague product claim).  
3. Generate a gap analysis when possible; keep an abstain/partial case available.

## SC-003 — Citations usable

For each reviewer, answer **Yes / No**:

| # | Check | Y/N |
|---|-------|-----|
| 1 | Citations list shows framework paths (not invented URLs) | |
| 2 | Opening a citation/passage matches the claim’s source | |
| 3 | Abstain / refuse does **not** invent citations | |
| 4 | Partial answers surface unknowns instead of fake certainty | |
| 5 | Operator can find “where this came from” without hunting chat history | |

**Pass rule (SC-003)**: ≥4/5 Yes from ≥3 reviewers (or project charter threshold).

## SC-009 — Evidence binding / coverage honesty

| # | Check | Y/N |
|---|-------|-----|
| 1 | Coverage badge (covered / partial / abstain) matches the prose | |
| 2 | Scope soft-confirm appears before deep generate when map/journey expands scope | |
| 3 | Product claims without evidence land as unknowns or refuse — not silent “covered” | |
| 4 | Gap artefact (when generated) separates framework vs product vs unknown | |
| 5 | Debris / prompt text never appears as an “unknown” the operator must answer | |

**Pass rule (SC-009)**: ≥4/5 Yes from ≥3 reviewers.

## Score sheet

| Reviewer | Date | SC-003 (/5) | SC-009 (/5) | Notes |
|----------|------|-------------|-------------|-------|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |
| 5 | | | | |

After humans complete this sheet, update `specs/010-lemo-client-surface/VERIFICATION.md` and `SPECS.md` — not before.

# Codebase / product current-state assessment

**id:** `skill-codebase-current-state`  
**Purpose:** Map a local product or codebase readiness ask to Phase 1 current-state and relevant Twelve Dimensions (including business alignment when evidenced).

## User Spec slice

Assess local product current state for Phase 1 scoping

## When to use

- assess codebase
- product current state
- local repo readiness
- assess local product codebase for market readiness
- share a repo for gap analysis

## Steps

1. Interpret the ask against Phase 1 current-state
2. Identify relevant dimensions with framework evidence
3. Prefer local repo_path over remote URLs for product signals
4. When tools available, optionally generate/validate GapAnalysis; otherwise leave a checklist scope

## Success

- **Outcome:** Phase 1 / dimensions scope with framework refs suitable for gap_analysis
- **Trajectory:** Interpret ask → Phase 1 + dimensions → prefer local repo_path → optional generate_deliverable

## Recovery

- **Remote URL without repo_path** → Refuse remote-only; ask for local path
- **Market-size ask without framework evidence** → Abstain on market claims

## Tools

- **Required:** (none — offline-valid)
- **Optional:** search_framework, explain_topic, generate_deliverable, validate_deliverable
- **Forbidden:** (none)

## Framework refs

- `part-07-implementation-and-roadmap/phases/01-understand-current-state.md`
- `part-02-organizational-and-management/04-twelve-dimensions.md`
- `part-02-organizational-and-management/dimensions/09-business-alignment.md`

_Compiled from curated `skills.json`. Do not invent framework doctrine._

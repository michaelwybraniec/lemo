# Compose a GapAnalysis deliverable

**id:** `skill-gap-analysis-compose`  
**Purpose:** Compose a framework-grounded GapAnalysis from a situation (and optional local repo), using existing generate/validate when available.

## User Spec slice

Produce a validated GapAnalysis for one situation

## When to use

- gap analysis
- generate gap analysis
- framework gaps for our situation

## Steps

1. Clarify situation and optional local repo_path
2. Ground on Phase 1 / current-state template citations
3. If MCP available: generate_deliverable type=gap_analysis then validate_deliverable
4. If MCP unavailable: leave a covered/gaps/recommendations checklist with framework refs only

## Success

- **Outcome:** Scoped situation with citations; when tools available, validated gap_analysis deliverable
- **Trajectory:** Scope → optional discover related skills → generate_deliverable(gap_analysis) → validate

## Recovery

- **Tools unavailable** → Complete offline checklist scope + framework refs only
- **Unsupported deliverable type** → Refuse; only gap_analysis is enabled

## Tools

- **Required:** (none — offline-valid)
- **Optional:** search_framework, explain_topic, skills_discover, generate_deliverable, validate_deliverable
- **Forbidden:** (none)

## Framework refs

- `part-07-implementation-and-roadmap/phases/01-understand-current-state.md`
- `templates/current-state-assessment.md`

_Compiled from curated `skills.json`. Do not invent framework doctrine._

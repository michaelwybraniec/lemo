# Implementation roadmap phase selection

**id:** `skill-implementation-roadmap-phase`  
**Purpose:** Select roadmap phases that the framework documents for a transformation journey.

## User Spec slice

Choose documented roadmap phases for a transformation start

## When to use

- implementation roadmap
- phased transformation
- where to start rollout

## Steps

1. Match the situation to documented Part VII phases
2. Return only phases with framework evidence
3. Confirm starting phase with the user

## Success

- **Outcome:** Candidate phases with framework refs only
- **Trajectory:** Match situation → documented phases → return evidenced phases only

## Recovery

- **Phase not documented** → Abstain; do not invent phases
- **User wants all phases at once** → Propose ≤2 phases and soft-confirm

## Tools

- **Required:** (none — offline-valid)
- **Optional:** search_framework, explain_topic
- **Forbidden:** (none)

## Framework refs

- `part-07-implementation-and-roadmap/phases/01-understand-current-state.md`
- `part-07-implementation-and-roadmap/phases/02-establish-strategic-alignment.md`

_Compiled from curated `skills.json`. Do not invent framework doctrine._

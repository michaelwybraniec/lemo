# Phase 3 — Define engineering standards

**Purpose:** Turn alignment into a usable engineering source of truth: architecture, coding, testing, review, and ADR practices teams and agents can follow.

**Related Dimensions:** [7](../../part-02-organizational-and-management/dimensions/07-architecture-platform.md), [8](../../part-02-organizational-and-management/dimensions/08-engineering-excellence.md)

## Entry criteria

- Phase 2 strategic foundation approved.
- Agreement on what must be mandatory vs flexible (Part I / §5).
- Owners for standards docs assigned.

## Activities

1. Document architectural principles.
2. Document Domain-Driven Design boundaries where applicable.
3. Document Hexagonal Architecture principles where applicable.
4. Establish coding standards.
5. Establish testing expectations.
6. Establish code review expectations.
7. Define AI-generated code verification.
8. Define documentation standards.
9. Introduce or update ADR practices.

## Checklist

- [ ] Architecture principles published in one findable place
- [ ] Coding + testing + review expectations written
- [ ] AI-generated code verification rules explicit
- [ ] ADR practice live ([template](../../templates/architecture-decision-record.md))
- [ ] Docs discoverable by humans and agents (paths / index)
- [ ] “Flexible vs mandatory” called out so teams are not over-constrained

## Artifacts

- Engineering standards / coding framework (see [§5](../../part-03-engineering-operating-model/05-technical-alignment.md))
- [Architecture Decision Record](../../templates/architecture-decision-record.md)
- Links from [Agentic SDLC](../../part-03-engineering-operating-model/07-agentic-sdlc.md) promote / review bar

## Owners

| Role | Responsibility |
|------|----------------|
| Architecture / platform lead | Architecture principles and ADRs |
| EM + senior ICs | Coding, testing, review bar |
| Security (consult) | Verification expectations for AI-generated code |

## Exit criteria

- Standards are published and pointed to from onboarding / agent context.
- At least one ADR recorded with the new practice.
- Teams know where to look; “tribal only” rules are retired or written down.

**Deliverable:** Engineering standards and coding framework.

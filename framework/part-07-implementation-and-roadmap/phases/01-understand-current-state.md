# Phase 1 — Understand the current state

**Purpose:** Establish a factual baseline of architecture, practices, AI use, quality, and operations — without redesigning the organization yet.

**Related Dimensions:** [4](../../part-02-organizational-and-management/dimensions/04-ai-enablement.md), [7](../../part-02-organizational-and-management/dimensions/07-architecture-platform.md), [8](../../part-02-organizational-and-management/dimensions/08-engineering-excellence.md), [10](../../part-02-organizational-and-management/dimensions/10-ai-investment.md), [12](../../part-02-organizational-and-management/dimensions/12-technical-operations.md)

## Entry criteria

- Leadership agrees a current-state assessment is the first step (not a big-bang AI rollout).
- A named owner for the assessment (usually an EM or platform lead) is assigned.
- Access exists to architecture notes, repos, monitoring, and AI tooling spend.

## Activities

1. Understand current engineering architecture.
2. Identify existing development practices.
3. Understand team differences.
4. Identify current AI tools.
5. Assess AI adoption.
6. Understand existing testing and quality practices.
7. Identify production service owners.
8. Review monitoring and incident procedures.
9. Assess backups and recovery capabilities.
10. Identify current AI-related spending.

## Checklist

- [ ] Architecture map (systems, boundaries, ownership) drafted
- [ ] Practices inventory (branching, review, testing, release) per major team
- [ ] AI tools and adoption levels listed (who uses what, for what)
- [ ] Service owners and on-call / incident paths identified
- [ ] Monitoring / alerting gaps noted
- [ ] Backup and recovery posture summarized
- [ ] AI spend categories and owners identified
- [ ] Gaps vs assumptions explicitly called out

## Artifacts

- [Current-state assessment](../../templates/current-state-assessment.md) (required)
- Optional: links into Dimension 7 / 8 / 12 source docs as appendix

## Owners

| Role | Responsibility |
|------|----------------|
| Engineering Manager / assessment lead | Drive interviews and write the assessment |
| Tech / architecture lead | Architecture and standards truthfulness |
| Ops / SRE (if present) | Monitoring, incident, recovery accuracy |
| Finance / EM | AI spend categories |

## Exit criteria

- Written assessment exists and is reviewed with leadership.
- Top gaps are prioritized (not a wishlist dump).
- Decision: proceed to Phase 2 with a shared picture of the starting point.

**Deliverable:** Current-state assessment.

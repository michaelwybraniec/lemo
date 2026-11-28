# Phase 5 — Introduce operational readiness

**Purpose:** Match faster development with monitoring, ownership, incident severity, escalation, rollback, and recovery — so speed does not outrun detection and recovery.

**Related Dimensions:** [12](../../part-02-organizational-and-management/dimensions/12-technical-operations.md)

## Entry criteria

- Service ownership model from earlier phases (or Phase 1) is known.
- Agents or AI-accelerated delivery is about to increase change volume (or already has).
- Access to monitoring, runbooks, and backup/DR status.

## Activities

1. Confirm service ownership.
2. Review monitoring and alerting.
3. Establish incident severity definitions.
4. Define incident leadership.
5. Create escalation paths.
6. Document rollback procedures.
7. Verify backups.
8. Test recovery procedures.
9. Define disaster recovery requirements.
10. Introduce AI-assisted incident analysis where appropriate.

## Checklist

- [ ] Every critical service has a named owner
- [ ] Monitoring / alerting covers user-facing and agent-driven paths
- [ ] Severity model + escalation paths published
- [ ] Rollback / promote reverse path documented ([promote gate](../../templates/promote-gate-checklist.md))
- [ ] Backup + recovery tested (not only documented)
- [ ] [Blameless postmortem](../../templates/blameless-postmortem.md) template adopted
- [ ] AI incident-assist (if any) has clear autonomy limits (Part V)

## Artifacts

- Incident / recovery framework (see [Part V](../../part-05-incident-and-crisis/10-hybrid-incident-management.md))
- [Promote gate checklist](../../templates/promote-gate-checklist.md)
- [Blameless postmortem](../../templates/blameless-postmortem.md)

## Owners

| Role | Responsibility |
|------|----------------|
| Service owners | Monitoring, runbooks, rollback |
| Ops / SRE / EM | Severity model, escalation, DR |
| Security | Incident data handling / AI assist limits |

## Exit criteria

- Ops readiness signed off for services in AI-accelerated paths.
- Promote gate includes operational checks, not only feature completeness.
- Team can run a recovery drill and a postmortem with the templates.

**Deliverable:** Incident management and recovery framework.

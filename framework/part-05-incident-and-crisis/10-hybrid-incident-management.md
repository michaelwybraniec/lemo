# 10. Human–AI Hybrid Incident Management


This is a critical part of the framework.

The increased speed of development means operational capabilities must evolve accordingly.

More frequent changes create more opportunities for defects, unexpected interactions and production incidents.

The organization needs a clearly defined crisis management and recovery strategy.

The objective is not to prevent every possible incident. It is to ensure the organization can detect, understand, contain and recover from incidents effectively.

### 9.1 Current-state assessment

Before introducing a new operational model, establish what already exists.

The assessment should identify:

- Current monitoring tools.
- Existing alerting mechanisms.
- Production service ownership.
- Existing incident procedures.
- Existing escalation paths.
- Backup systems.
- Recovery capabilities.
- Disaster recovery documentation.
- Deployment rollback capabilities.
- Existing runbooks.
- Existing AI-assisted operational tools.
- Gaps in documentation and ownership.

The organization should not assume that a recovery system exists simply because backups or infrastructure automation are available.

A backup is only useful if it can be restored successfully.

### 9.2 Incident severity model

A practical starting model:

| Severity | Meaning | Response |
|---|---|---|
| SEV 1 — Critical | Major service outage, significant data risk or severe customer impact. | Immediate coordinated response, designated Incident Lead and leadership escalation. |
| SEV 2 — High | Significant degradation or substantial impact on an important service. | Urgent engineering response and active coordination. |
| SEV 3 — Medium | Limited functionality or localized service disruption. | Normal engineering incident process with clear ownership. |
| SEV 4 — Low | Minor issue with limited impact and an available workaround. | Track and resolve through normal engineering work. |

The actual severity definitions should be calibrated to the organization’s services and customer commitments.

### 9.3 Human responsibilities during incidents

Humans remain responsible for:

- Determining incident severity.
- Coordinating the response.
- Making high-impact decisions.
- Communicating with relevant stakeholders.
- Approving sensitive recovery actions.
- Deciding when a service is safe to restore.
- Ensuring customer impact is addressed.
- Leading post-incident learning.

### 9.4 AI responsibilities during incidents

AI agents can:

- Analyze alerts.
- Collect relevant logs.
- Identify affected services.
- Compare current behavior with historical patterns.
- Analyze recent deployments.
- Correlate related events.
- Suggest possible causes.
- Prepare diagnostic reports.
- Recommend mitigation.
- Prepare rollback instructions.
- Track incident progress.
- Draft postmortem documentation.

The agents should support the Incident Lead rather than replace the human coordination role.

### 9.5 Incident response lifecycle

**Stage 1 — Detection**

Monitoring systems or agents identify a potential issue.

**Stage 2 — Triage**

The incident is assessed, classified and assigned an owner.

**Stage 3 — Investigation**

Humans and AI agents gather evidence and identify possible causes.

**Stage 4 — Containment**

The team takes appropriate steps to prevent further impact.

**Stage 5 — Mitigation**

A temporary or permanent solution reduces the impact.

**Stage 6 — Recovery**

The affected service is restored.

**Stage 7 — Verification**

The team confirms that the service is functioning correctly.

**Stage 8 — Communication**

Relevant stakeholders receive appropriate updates.

**Stage 9 — Post-incident review**

The team identifies contributing factors and improvements.

### 9.6 Recovery strategy

The recovery strategy must cover:

- Rollback procedures.
- Database recovery.
- Backup restoration.
- Service restart procedures.
- Infrastructure recovery.
- Configuration recovery.
- Data integrity verification.
- External dependency failures.
- Communication and escalation.
- Recovery ownership.

### 9.7 Recovery objectives

Two important measures must be established.

**Recovery Time Objective (RTO)**

The maximum acceptable time to restore a service after a disruption.

**Recovery Point Objective (RPO)**

The maximum acceptable amount of data loss, expressed in time.

These objectives should be established according to the criticality of the service and actual business requirements.

### 9.8 Disaster recovery

A disaster recovery plan must specify:

- Which systems are critical.
- Where backups are stored.
- Who can access them.
- How restoration is performed.
- Which dependencies must be restored first.
- Who coordinates recovery.
- How recovery is verified.
- How customers and stakeholders are informed.

Recovery procedures should be tested periodically.

### 9.9 AI agent autonomy during incidents

Incident-related agents should have carefully defined permissions.

For example:

| Action | Proposed control |
|---|---|
| Read logs | Autonomous within approved access |
| Analyze metrics | Autonomous |
| Identify affected services | Autonomous |
| Recommend a rollback | Autonomous recommendation |
| Prepare a recovery command | Human review |
| Execute a production rollback | Explicit authorization unless a narrowly defined pre-approved policy applies |
| Modify production data | Strict approval and safeguards |
| Restore backups | Explicit authorization and verification |
| Confirm service recovery | Agent analysis plus human confirmation for critical incidents |

### 9.10 Blameless postmortems

Every significant incident should generate organizational learning.

A postmortem should document:

- What happened.
- When it happened.
- What was affected.
- How it was detected.
- What actions were taken.
- What worked.
- What did not work.
- What contributed to the incident.
- How recovery occurred.
- What should change.

The purpose is to improve systems and processes rather than assign blame.

---

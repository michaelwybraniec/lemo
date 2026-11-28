# 17. Existing Frameworks Relevant to This Framework


This framework does not need to invent every management or engineering concept from scratch.

Several established industry frameworks provide useful foundations.

They address different parts of the problem and should be combined selectively.

For **hexagonal architecture, DDD, ADRs** and a full **credits** list, see [Foundations, design elements and credits](./foundations-and-credits.md).

### 16.1 DORA

**DevOps Research and Assessment**

DORA focuses on software delivery performance and the capabilities associated with high-performing technology organizations.

Its established delivery metrics include:

- Deployment frequency.
- Lead time for changes.
- Change failure rate.
- Time to restore service.

**Relevance to this framework**

Useful for understanding whether AI is improving delivery speed without degrading stability.

### 16.2 SPACE

SPACE is a multidimensional framework for understanding developer productivity.

Its dimensions are:

- Satisfaction and well-being.
- Performance.
- Activity.
- Communication and collaboration.
- Efficiency and flow.

**Relevance to this framework**

Useful because AI productivity cannot be understood solely through code output or task counts.

### 16.3 Google Site Reliability Engineering

SRE applies software engineering principles to the operation and reliability of services.

Important concepts include:

- Service Level Indicators.
- Service Level Objectives.
- Error budgets.
- Monitoring.
- Incident management.
- Postmortems.
- Reliability engineering.

**Relevance to this framework**

Particularly useful for developing incident response, service ownership and recovery capabilities.

### 16.4 Team Topologies

Team Topologies provides an approach to organizing teams and defining how they interact.

Important team types include:

- Stream-aligned teams.
- Platform teams.
- Enabling teams.
- Complicated-subsystem teams.

**Relevance to this framework**

Useful when defining ownership boundaries and reducing unnecessary coordination between teams.

### 16.5 NIST AI Risk Management Framework

The NIST AI Risk Management Framework provides guidance for identifying, assessing and managing AI-related risks.

It organizes AI risk management around:

- Govern.
- Map.
- Measure.
- Manage.

**Relevance to this framework**

Useful for defining agent governance, AI permissions, risk evaluation and monitoring.

### 16.6 NIST Generative AI Profile

Provides additional guidance for risks associated with generative AI systems.

Relevant topics include:

- Reliability.
- Information integrity.
- Data privacy.
- Security.
- Human oversight.
- Evaluation.

### 16.7 ISO/IEC 42001

An international standard for establishing and improving an AI management system.

It addresses organizational governance, policies, responsibilities, controls and continuous improvement.

**Relevance to this framework**

Useful as a reference for structured AI governance, even if formal certification is not an immediate objective.

### 16.8 How the frameworks fit together

| Framework | What it contributes |
|---|---|
| DORA | Delivery performance |
| SPACE | Developer productivity |
| SRE | Reliability and incident management |
| Team Topologies | Organizational structure and team interaction |
| NIST AI RMF | AI risk management |
| NIST Generative AI Profile | Generative AI risk guidance |
| ISO/IEC 42001 | AI management governance |

This framework combines these foundations with an explicit human–AI engineering operating model and a specialized agent strategy.

---

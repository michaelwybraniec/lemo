# Foundations, design elements and credits

This framework is not a blank-slate invention. It **stands on established design elements** (how software is structured) and **industry frameworks** (how organizations measure and govern delivery). This page lists the elements that matter most here, then credits the sources.

For delivery metrics, productivity, reliability, team shape and AI risk standards, see [§17 Existing frameworks](./17-existing-frameworks.md). Architecture detail lives mainly in [Dimension 7](../part-02-organizational-and-management/dimensions/07-architecture-platform.md) and the [Agentic SDLC](../part-03-engineering-operating-model/07-agentic-sdlc.md).

---

## 1. Foundational design elements (use these)

These are **non-negotiable mental models** for AI-native engineering in this framework. Agents and humans should share them.

| Element | What it is | Why it matters here |
|---------|------------|---------------------|
| **Hexagonal architecture** (ports & adapters) | Core business logic isolated behind ports; databases, UIs, LLMs and vendors plug in as adapters | Agents can change adapters without rewriting the product core; Dimension 7 + Agentic SDLC assume this |
| **Domain-Driven Design (DDD)** | Model software around business domains, bounded contexts and shared language | Keeps agent work inside clear domain boundaries; reduces cross-context mess |
| **Ubiquitous language** | Same terms in Specs, code, ADRs and agent prompts | Specs and agents stop inventing parallel vocabularies |
| **Bounded context** | Explicit boundary where one model/language is consistent | Stops “god services” and agent sprawl across domains |
| **Test-first / test-driven slices** | Done bar and failing tests before (or with) implementation | AI speed without a done bar creates unverified bulk |
| **Architecture Decision Records (ADRs)** | Short, durable records of lasting technical decisions | Agents inherit constraints; humans can audit why a path was chosen |
| **Promote gate** | Explicit human-reviewed checklist before production | Separates “agent drafted” from “org accepted” |
| **Blameless learning** | Postmortems and retros that improve the system, not blame individuals | Required for agent incidents and promote-gate failures |

### Hexagonal (ports & adapters) — short form

- **Core** — domain rules and use-cases; no framework or vendor lock-in.
- **Port** — interface the core depends on (or exposes).
- **Adapter** — concrete DB, HTTP, UI, queue, or **LLM/tool** implementation of a port.
- **Rule for agents:** prefer changing or adding adapters; do not drag infrastructure into the core.

### DDD — short form

- **Domain / subdomain** — areas of business knowledge.
- **Bounded context** — where one model means one thing.
- **Domain model** — concepts and rules inside that context.
- **Rule for agents:** name things with the ubiquitous language of the context you are in; do not “helpfully” merge contexts.

### How these connect to the rest of the framework

```text
User Spec + eval     →  what “done” means
DDD boundaries       →  where the change belongs
Hexagonal ports      →  what may touch infra / AI tools
Tests + promote gate →  what may ship
DORA / SRE / NIST…   →  how we judge outcomes and risk  (§17)
```

---

## 2. Industry frameworks (selective combination)

Do **not** treat the list below as a shopping cart to implement in full. Combine selectively.

| Source | Primary contribution in this framework |
|--------|----------------------------------------|
| **DORA** | Delivery performance (throughput vs stability) |
| **SPACE** | Developer productivity beyond LOC / task count |
| **Google SRE** | SLIs/SLOs, error budgets, incidents, postmortems |
| **Team Topologies** | Team types and interaction modes (ownership) |
| **NIST AI RMF** (+ GenAI Profile) | Govern / Map / Measure / Manage for AI risk |
| **ISO/IEC 42001** | Structured AI management system (reference, not mandatory certification) |

Detail and “how they fit together”: [§17](./17-existing-frameworks.md).

---

## 3. Credits and acknowledgements

This working framework **draws on** (and should credit) the following. Affiliation or endorsement is **not** implied. Prefer primary sources when teaching or citing.

### Design & architecture

| Credit | Contribution we rely on |
|--------|-------------------------|
| **Alistair Cockburn** — Hexagonal Architecture (“ports and adapters”) | Core / port / adapter separation used in Dimension 7 and Agentic SDLC |
| **Eric Evans** — *Domain-Driven Design* | Bounded context, ubiquitous language, domain modeling |
| **Robert C. Martin** and related “clean” / dependency-rule writing | Dependency direction: details depend on policy (aligned with hexagonal practice) |
| **Michael Nygard** — Architecture Decision Records (ADR practice) | Lightweight decision records in the working pack |

### Delivery, productivity & reliability

| Credit | Contribution we rely on |
|--------|-------------------------|
| **DORA / DevOps Research & Assessment** (Forsgren, Humble, Kim and collaborators) | Delivery metrics and capability framing |
| **SPACE** (Forsgren, Storey, Maddila, Zimmermann, et al., Microsoft Research & collaborators) | Multidimensional developer productivity |
| **Google SRE** books and practices | SLIs/SLOs, error budgets, incident culture |
| **Matthew Skelton & Manuel Pais** — *Team Topologies* | Team types and interaction modes |

### AI risk & governance

| Credit | Contribution we rely on |
|--------|-------------------------|
| **NIST** — AI Risk Management Framework and Generative AI Profile | Risk vocabulary and Govern/Map/Measure/Manage |
| **ISO/IEC 42001** | AI management system structure (optional formal path) |

### People, product & coaching practices

| Credit | Contribution we rely on |
|--------|-------------------------|
| **Center for Creative Leadership (CCL)** — Situation–Behavior–Impact (SBI); **Sloan R. Weitzel**, *Feedback That Works* (2000); foundational CCL work associated with **Robert Dorn** (Leadership Development Program) | Original **SBI** feedback model |
| **David Daupeyroux** | Extended SBI with **Next Steps** → **SBIN** (Dimension 1; agent closed-loop in Part IV §9.4) |
| **David Pereira** | Competitive anti-copy (“never a better shadow”); outcomes, health checks, feature-usage audits (Dimension 9 / productivity) |
| **Ravi Mehta** — Product Competency Wheel | Shared competency ladder for product / AI-native career paths (Dimension 1; Dimension 9 product stack) |

### This framework

| Credit | Role |
|--------|------|
| **Michael Wybraniec** | Author of the **Lemo** AI-Native Engineering Management & Operating Framework (working document under `framework/`) |

### How to credit in your org

When you adopt pieces of this framework, credit **both**:

1. The **upstream** sources above that you actually use (e.g. “DORA metrics + hexagonal boundaries + NIST AI RMF vocabulary”).
2. This framework as the **operating glue** (Dimensions, Phases, Agentic SDLC, templates, agent governance).

Do not present DORA, Team Topologies, or NIST material as original to this document.

---

## 4. What is *not* a substitute

| If you only adopt… | You still need… |
|--------------------|-----------------|
| Hexagonal + DDD | Agent permissions, promote gate, Specs/evals |
| DORA metrics alone | SPACE-like human signal; AI cost/risk ownership |
| NIST controls alone | Delivery path (SDLC) and team decision rights |
| This framework’s templates alone | Real architectural boundaries and evidence-based maturity |

---

*Related:* [Dimension 7 — Architecture and platform](../part-02-organizational-and-management/dimensions/07-architecture-platform.md) · [§7 Agentic SDLC](../part-03-engineering-operating-model/07-agentic-sdlc.md) · [§17 Existing frameworks](./17-existing-frameworks.md) · [Glossary](../part-11-glossary/README.md)

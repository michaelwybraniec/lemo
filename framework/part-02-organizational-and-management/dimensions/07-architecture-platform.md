# DIMENSION 7 — Architecture and Engineering Platform

**Purpose**

Establish a technical foundation that supports maintainability, scalability, collaboration and AI-assisted development.

Architecture becomes particularly important when development capacity increases significantly.

AI can produce code quickly, but without clear architectural boundaries it can also increase inconsistency, duplication and technical complexity.

**Scope**

- Software architecture.
- Domain-Driven Design.
- Hexagonal architecture.
- Separation of concerns.
- Technical boundaries.
- Shared infrastructure.
- Developer experience.
- Technical debt.
- Scalability.
- Maintainability.

**Architectural principles**

The organization should establish a shared understanding of:

1. How the application is structured.
2. How business domains are separated.
3. How components communicate.
4. Which dependencies are acceptable.
5. How external services are integrated.
6. How business logic is isolated.
7. How technical decisions are documented.
8. How architecture evolves safely.

**Domain-Driven Design (DDD)**

An approach to software design that organizes the system around business domains and the language and concepts associated with them.

Important DDD concepts:

- Domain: An area of business knowledge.
- Subdomain: A distinct part of a larger business domain.
- Bounded context: A boundary within which a particular domain model and language have consistent meaning.
- Ubiquitous language: Shared terminology used by technical and business participants.
- Domain model: A representation of the business concepts and rules relevant to a particular domain.

**Hexagonal Architecture**

An architectural approach that separates core business logic from external technologies through interfaces called ports and implementations called adapters.

Credits and how hexagonal / DDD sit beside DORA, Team Topologies and NIST: [Foundations, design elements and credits](../../part-09-external-frameworks/foundations-and-credits.md).

The main objective is to prevent business logic from becoming tightly coupled to databases, frameworks, external services or delivery mechanisms.

Important concepts:

- Core: The central business logic.
- Port: An interface through which the core interacts with external systems.
- Adapter: An implementation connecting an external technology to a port.
- Dependency direction: The intended direction of dependencies, with external details depending on the core rather than controlling it.

**Why these architectural approaches matter for AI**

AI-generated code must operate within understandable architectural boundaries.

Clear boundaries help agents:

- Understand where code belongs.
- Avoid inappropriate dependencies.
- Respect business logic.
- Reuse existing interfaces.
- Reduce duplication.
- Produce more consistent implementations.
- Make changes that are easier to review.

**Definition: Technical debt**

The future cost of technical shortcuts or design decisions that make software harder to maintain, change or extend.

**Definition: Developer experience**

How effectively and easily engineers can perform their work using available tools, systems, documentation and processes.

---

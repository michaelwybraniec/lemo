# DIMENSION 5 — Workflow Transformation and Agentic Engineering

**Purpose**

Redesign engineering workflows around the capabilities of humans and AI agents.

The objective is to reduce manual coordination, repetitive work and unnecessary handoffs.

**Scope**

- Workflow analysis.
- Task decomposition.
- AI delegation.
- Human–AI collaboration.
- Agent orchestration.
- Automated testing.
- Code generation.
- Review and verification.
- Workflow optimization.

**Responsibilities**

1. Map important existing engineering workflows.
2. Identify tasks suitable for AI execution.
3. Separate tasks requiring human judgment.
4. Define where agents can work independently.
5. Establish human review points.
6. Introduce automated verification.
7. Identify opportunities for end-to-end automation.
8. Measure improvements.
9. Refine workflows based on evidence.

**Example: AI-native development workflow**

1. Human defines the problem and desired outcome.
2. AI helps analyze the requirements.
3. AI prepares an implementation proposal.
4. Human validates the approach where necessary.
5. Coding agent implements the change.
6. Testing agent generates and executes tests.
7. Review agent analyzes the implementation.
8. Human verifies the result according to risk.
9. Approved changes enter the release workflow.
10. Monitoring and operational agents observe the resulting system behavior.

Not every task requires every stage or agent.

**Definition: Agentic workflow**

A workflow in which one or more AI agents execute tasks or steps toward a defined objective.

**Definition: Task decomposition**

Breaking a larger task into smaller units that can be assigned, executed and verified.

**Definition: Workflow orchestration**

Coordinating the sequence and interaction of tasks, people, tools and agents.

**Skill packaging (pointer)**

Reusable workflows may be packaged as skills (`SKILL.md` + optional scripts / refs) with progressive loading and a numbered-step quality bar. See Part IV §9.3a.

**Delivery spine (pointer)**

Day-to-day change flow — User Spec, test-first delivery, merge request, and promote gate — lives in Part III §7 (Agentic Software Development Life Cycle). Dimension 5 redesigns workflows; §7 is how those workflows ship.

---

# DIMENSION 9 — Business Alignment and Strategic Direction

**Purpose**

Ensure engineering contributes to business objectives and customer value.

AI makes implementation cheaper and potentially faster. This increases the importance of selecting the right problems to solve.

The organization should avoid confusing the ability to build something quickly with the business justification for building it.

**Scope**

- Company strategy.
- Product direction.
- Customer problems.
- Product opportunities.
- Technical feasibility.
- Prioritization.
- Business impact.
- Product–engineering collaboration.

**Responsibilities**

1. Maintain alignment with company objectives.
2. Understand important customer problems.
3. Evaluate product opportunities.
4. Provide technical feasibility assessments.
5. Identify technical risks and dependencies.
6. Support product discovery.
7. Communicate the implications of engineering decisions.
8. Help prioritize work based on value and feasibility.

**Decision principle**

The CEO retains final business prioritization and strategic authority.

Engineering contributes technical insight, feasibility, risks, cost estimates and opportunities.

Principles below are grouped by theme. Related agent and measurement practices live in Part IV §9.x, Part VI §11.x, and Dimension 11 — cross-linked where relevant.

---

#### 9A — Impact and differentiation

**Product-equals-impact principle**

It is a false understanding that the product (or AI engineering) job is to make sure things get done — that is project management. The job is ensuring the **impact** of what the team works on. Prefer collaboration and shared understanding of what we are trying to do and what we are trying to get over perfect docs, handovers, or throughput alone. Agent and feature volume without named impact is not success. Cross-link: Part IV agent definitions must state the outcome they exist to improve.

**Competitive anti-copy principle (David Pereira)**

Source: David Pereira — **“you can never be a better shadow.”**

Study competitors to understand what the market expects, then deliberately diverge. Differentiation comes from the organization’s own users, data, and constraints — not from cloning rival feature lists. Blind copying makes the organization a late follower. Competitive awareness informs positioning; customer evidence and product strategy decide what to build.

---

#### 9B — Strategy stack and AI product posture

**Top-down define / bottom-up evaluate principle (Ravi Mehta)**

Source: Ravi Mehta — [Product Strategy Stack](https://www.ravi-mehta.com/product-strategy-stack/) (with Zainab Ghadiyali / Reforge).

**Define top-down.** Align work through the Product Strategy Stack before committing engineering effort:

1. Company Mission — the world the company sees and the change it wants.
2. Company Strategy — the logical plan to bring that mission into being.
3. Product Strategy — how the product drives its part of company strategy (connective tissue).
4. Product Roadmap — the sequence that implements product strategy.
5. Product Goals — quarterly and day-to-day outcomes that measure progress against strategy.

**Evaluate bottom-up.** When a quarterly goal does not land, do not only mark it missed. Trace upward: was the goal wrong, the roadmap sequencing wrong, the product or company strategy off, or the mission no longer true? Goals inform strategy; they are not a checkbox list detached from the stack.

Difficulty prioritizing AI features or agent work is often a strategy-stack gap, not an execution gap. Do not set product goals in isolation from roadmap and strategy, and do not treat hitting a metric as proof that strategy advanced.

**Platform-ambition principle**

Prefer expanding the surface of solvable customer problems inside the organization’s product (platform) over shipping AI as an adjacent bolt-on that platforms will absorb. Cross-link: Ravi’s platform-vs-adjacent disruption framing; unique data + product actions (Part IV §9.8).

**Deepen-the-product, don't-recreate-the-model principle**

Win with deep understanding of the organization’s own capabilities, systems, proprietary data, and product actions bound to off-the-shelf models — not by building or fine-tuning a proprietary foundation model. Cross-link: Part IV §9.8.

**AI Maker Matrix principle (Ravi Mehta)**

Source: Ravi Mehta — AI Maker Matrix.

**Structure (taste × craft):**

| | High craft | Low craft |
|---|---|---|
| **High taste** | **Amplify** experts (e.g. Cursor) | **Empower** new creatives (e.g. Midjourney, Lovable) |
| **Low taste** | (less emphasized) | **Delegate** whole task (e.g. Synthesia, Devin) |

**Practice:** Before committing an AI feature or specialized agent, declare the primary archetype (empower / amplify / delegate). A combination is allowed; one primary still required. Do not design one UX for all three.

**Separate tools (not the Maker Matrix):** AI disruption / business-model risk assessment (use case · growth · defensibility · business model + cost) and **provider flexibility / abstractability** (open→close markets). Those belong with Dimension 10 / vendor strategy — do not conflate them with archetype targeting.

**Related (not relocated — kept in home sections):**

- **AI with and without** — Part IV §9.7 Package AI as jobs / turn-it-off cluster.
- **Enterprise IP / proprietary controllable AI** — Dimension 11.
- **Package AI as jobs, not tech** (Ravi Mehta) — Part IV §9.7.

---

#### 9C — Discovery and dual-track

**Dual-track principle (Ant Murphy)**

Source: Ant Murphy — Dual Track (Discovery + Delivery).

Run discovery and delivery as continuous, parallel tracks so learning pace and shipping pace stay in equilibrium. Discovery de-risks; it is not a silver bullet. Shipping V1 is itself a form of discovery: problem and solution are intertwined, so the first version is used to learn, then refined (often through a V2 and beyond).

Practical discovery menu (80/20): interview, prototype, survey, and existing data. Plan what the team will discover and what it will deliver in the same cadence. Do not skip problem validation because AI agents can ship faster — speed without the right problem is not business alignment.

Related product-discovery practices: **ten-by-ten interviews** and **solution-as-discovery** (Part IV §9.9–§9.10).

**Skip-full-discovery-when-small principle (Ant Murphy)**

Source: Ant Murphy — Dual Track (Discovery + Delivery).

> “If you don't need to put something through a full discovery process, don't. If your internal indicators are leaning towards go-do and it's small, then it's worth doing rather than investing in the de-risking, because you've already sort of got a gut sense that it's good to go.”

When confidence is high, size is small, and internal indicators lean go-do, skip the full discovery gamut. Still record the skip reason. Do not use this to skip problem validation on large, ambiguous, or AI-first bets.

**Don't-ask-permission principle (Pawel Huryn)**

Source: Pawel Huryn — Discovery and AI.

Pair with a problem-first rule: understand the real customer pain and context before committing to a solution — including before choosing AI. Do not invent problems shaped to fit AI capabilities.

Instead of waiting for approval to explore a problem, take initiative: talk to customers through available doors (support, CSAT/CES, bug reports, in-app surveys), or run a lightweight test or rough prototype yourself. Show concrete results — insights, experiments, or early evidence — and let permission follow once value is visible. Discovery ownership does not wait for a formal mandate.

---

#### Dimension 9 definitions

**Definition: Product discovery**

The process of understanding customer problems and exploring potential solutions before committing to implementation.

**Definition: Business impact**

The effect an activity or decision has on company objectives.

**Definition: Dual track**

A continuous discovery and continuous delivery operating pattern in which learning and shipping proceed in parallel under a shared cadence (Ant Murphy).

**Definition: Don't ask permission (discovery)**

Taking initiative to gather customer evidence or run a lightweight test without waiting for formal authorization, then presenting concrete results (Pawel Huryn).

**Definition: Competitive anti-copy**

Using competitor study for market awareness while refusing feature cloning; differentiation is grounded in own users, data, and constraints. Phrase origin: David Pereira (“never a better shadow”).

**Definition: Product equals impact**

Product and AI-engineering work judged by outcome and value created, not by volume of delivery or task completion. Distinct from project management’s “get it done” focus.

**Definition: Skip full discovery (when small)**

When confidence is high and the change is small, do not run a full discovery process — record the skip and ship to learn (Ant Murphy).

**Definition: Platform ambition (AI)**

Prefer becoming the primary work surface for a wider set of customer jobs over adjacent AI features that platforms can absorb (Ravi Mehta platform-vs-adjacent framing).

**Definition: AI Maker Matrix**

Ravi Mehta’s taste × craft 2×2 (empower / amplify / delegate). Use it to choose which AI archetype a feature or agent is built for. Distinct from disruption assessment and vendor abstractability.

**Definition: Product Strategy Stack**

Ravi Mehta’s five-layer alignment model: Company Mission → Company Strategy → Product Strategy → Product Roadmap → Product Goals. Define top-down; evaluate bottom-up.

---

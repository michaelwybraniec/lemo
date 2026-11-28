# 9. Standard Agent Definition and Responsibility Model


Every agent should be described using the same structure.

This prevents the organization from introducing agents with unclear responsibilities.

### 8.1 Required agent definition

**Agent name:** A recognizable name describing its purpose.

**Agent group:** The responsibility category it belongs to.

**Purpose:** Why the agent exists.

**Problem addressed:** The problem or inefficiency it is intended to solve.

**Scope:** What the agent is responsible for.

**Out of scope:** What it must not do.

**Inputs:** The information it receives.

**Outputs:** The results it produces.

**Tools and access:** The systems, repositories, APIs or infrastructure it can access.

**Permissions:** The actions it is authorized to perform.

**Autonomy level:** The degree of independent execution permitted.

**Human owner:** The person accountable for the agent.

**Human review:** Which outputs or actions require review or approval.

**Success criteria:** How its performance is evaluated — both **outcome** (correct result) and **trajectory** (right tools / order / recovery). See §9.3a.

**Impact / outcome (Dimension 9):** The named business or user impact the agent exists to improve — not task completion alone. See Dimension 9 product-equals-impact principle.

**Failure handling:** What happens when the agent cannot complete its task. Prefer an explicit error-recovery table (failure → fix); “try again” alone does not count.

**Monitoring:** How its behavior and performance are observed.

**Cost:** How its resource consumption is monitored.

**Escalation:** When it must stop and ask for human intervention.

**Stable spec (intent):** Goal, required / forbidden tool actions, success criteria, target agents / models. The spec is the durable contract; regenerate agent instructions when models or harnesses change. Do not treat a prompt file as the source of truth.

**Skill package (on disk):** Optional packaging of the workflow as a skill directory: `SKILL.md` (name, description, body) plus optional scripts and reference files. Progressive load: name + description always (~decision tokens); body when the skill runs; scripts / refs only when a step needs them. See §9.3a.

### 8.2 Agent responsibility principles

1. Every agent must have a clearly defined purpose.
2. Every agent must have a human owner.
3. Every agent must have explicit permissions.
4. Every agent must have defined boundaries.
5. Every agent must have measurable success criteria.
6. Every agent must have a failure-handling mechanism.
7. Every agent must have an appropriate autonomy level.
8. Every agent must produce outputs that can be evaluated.
9. Agents should not duplicate responsibilities without a reason.
10. Agents should not make business or technical decisions outside their delegated authority.
11. Every agent definition must name the impact or outcome it serves (Dimension 9 product-equals-impact principle) — throughput alone is not sufficient justification.
12. When a workflow is packaged as a skill, steps are numbered; each step has one objective and a soft verification before the next step.
13. Evaluation covers **outcome** and **trajectory** (did the agent use the expected tools, MCPs, and recovery path?) — not the final answer alone.

### 8.3 Agent lifecycle

The lifecycle should include:

1. Identify an opportunity.
2. Define the problem.
3. Specify the agent's responsibility.
4. Design its context and tools.
5. Define permissions and autonomy.
6. Build or configure the agent.
7. Test it using representative cases.
8. Evaluate reliability.
9. Deploy it within a limited scope.
10. Monitor performance.
11. Improve its instructions and workflow.
12. Expand autonomy only when justified.
13. Retire or replace it when appropriate.

**Graduation tiers (when multiple skills / agents exist)**

Promote only after eval + peer review (proportional to blast radius):

| Tier | Meaning | Bar |
|------|---------|-----|
| **Domain** | Team-owned workflow; one peer + CI | Useful locally; owner named |
| **Core** | Recommended across teams; platform review | Trajectory + outcome evals pass; monitoring live |
| **Always-on** | Default for everyone on first run | Highest quality / cost / safety bar; small curated set |

Limited deploy (§9.3 step 9) ≈ Domain. Expand autonomy (§9.3 step 12) ≈ move toward Core / Always-on only when justified. Retire when a better model or workflow makes it unnecessary.

### 8.3a Skill packaging, graduation, and eval shape (enterprise pattern)

Source pattern: Uber Engineering — agent skills marketplace / eval practice (2026). Adapted to typical product-engineering scale: adopt packaging and eval discipline; do **not** assume a 5,000-skill marketplace or a custom multi-agent CLI is required.

**Why it belongs here**

Dimensions 5–6 already treat workflows and specialized agents as first-class. This subsection makes packaging, promotion, and evaluation concrete so agents stay job-shaped, evaluable, and portable across harnesses (Cursor, Claude, Codex, internal).

**Skill packaging**

- One skill = one workflow (runbook, team process, or expert task).
- On disk: directory with `SKILL.md` + optional scripts / references.
- Progressive loading keeps thousands of descriptions cheap: always load name + description; load body when selected; load scripts / refs on demand.
- Keep a **stable spec** separate from generated instructions (§9.1). When the model or agent harness changes, recompile `SKILL.md` from the spec — do not rewrite intent ad hoc in chat.

**Skill quality bar (minimum)**

1. Numbered steps; one objective per step.
2. Each step gives a concrete action and checks its result before the next.
3. Error-recovery section: table of failures and fixes (“try again” does not count).
4. Named human owner; required / forbidden tools listed.
5. Success criteria state both outcome and trajectory expectations.

**Eval shape (guidance mix)**

Aim for a practical suite, not theatre:

| Share | Kind | What it checks |
|------:|------|----------------|
| ~5% | Golden | Fixed input → expected output (with tool mocks where useful) |
| ~80% | Real prompts | Graded on **trajectory** (right skills / tools / order / recovery) |
| ~15% | Author-judged | Nuance and domain judgment the suite cannot fully encode |

A 70–90% pass rate on non-deterministic runs is often more useful than a brittle 100%. Prefer imperfect early signal over slow, heavy measurement loops — same honesty bar as §11.6 thumbs signals.

**Telemetry (proportional)**

Record skill / agent identity, version, whether user or agent selected it, cost, latency, and errors. Prefer hooks that avoid shipping raw prompt text or file contents unless a higher-risk path requires it. Feed SBI-N logs (§9.4) and usage stats back to the skill owner.

**Framework fit**

- Product / delivery contracts still start from a **User Spec** (done bar, clock, eval) in the Agentic SDLC — see Part III §7.
- Skills implement slices of that User Spec; they do not replace it.
- Start with a small Domain skill set on the primary product spine; graduate to Core only when eval + cost justify it.

Section 9 practices are split into two pure clusters: **agent operations** (§9.4–§9.8) and **product discovery** (§9.9–§9.10). Discovery methods remain in Part IV so agent-enabled teams can apply them; Dimension 9C owns the dual-track framing and points here. Skill packaging / graduation (§9.3a) sits with agent operations.

---

#### Agent operations practices (§9.4–§9.8)

How agents are instructed, bounded, verified, packaged, and differentiated technically.

### 8.4 SBI-N work and self-review instructions (David Daupeyroux)

Source: **SBI** — Center for Creative Leadership (CCL); **SBIN** (SBI + Next Steps) — David Daupeyroux. People / coaching application: Dimension 1 (SBI with Next Steps principle).

Instruct every agent to structure significant work and self-review using **SBI-N** (Situation–Behavior–Impact–Next Steps).

Agents should not only complete tasks. They should leave a structured record of what they did and why it mattered.

**Instruction pattern for agents**

For every agent action that mattered — successful or failed — require the agent to log:

1. **Situation** — the context it acted in (task, constraints, inputs, environment).
2. **Behavior** — the action or change it took (tools used, files touched, decisions made).
3. **Impact** — the observed or expected effect (quality, risk, cost, latency, user or system outcome).
4. **Next Steps** — what should happen next (human review, retry, rollback, prompt change, guardrail update, handoff).

**Why this belongs in agent strategy**

- Every material agent action produces a comparable structured record.
- That record is usable as training data, evaluation cases, prompt improvement, and guardrail refinement.
- Self-review becomes measurable instead of narrative-only.
- Human owners can spot recurring failure modes and improve role definitions without reconstructing sessions from scratch.

**Operating rules**

- Include SBI-N logging in the agent's required outputs and success criteria.
- Prefer concise factual logs over long explanations.
- Log both good and bad outcomes; successful patterns matter as much as failures.
- Escalate when Impact is unclear or Next Steps require authority the agent does not have.
- Do not replace human accountability: SBI-N supports review; humans still own production decisions.

### 8.5 AI only in intelligence slots (Pawel Huryn)

Source: Pawel Huryn — Discovery and AI.

Most of a workflow should stay **deterministic**: clear rules, clear steps, and algorithmic answers. Orchestrate those steps with normal workflow tools (for example Zapier, n8n, or Make). Put AI **only** in the slots that need generation, interpretation, emotion reading, or fuzzy classification.

Agents do not change this rule. Do not move an entire process into the AI layer. Do not describe clearly defined rules by shoving them into prompts.

**Example:** A leave request routed by department rules to a manager, then to HR with a correct algorithmic path, needs no AI.

**Operating rules for agent design**

- Prefer deterministic orchestration for routing, triage, approvals, and integrations with a known correct answer.
- Place agents only where non-deterministic intelligence is required.
- Reject agent proposals that replace rules engines or workflow tools without a named generation or interpretation need.
- Keep human-owned boundaries and SBI-N logging (§9.4) for the intelligence slots that remain.

### 8.6 Sample ten to twenty before trusting AI summaries (Pawel Huryn)

Source: Pawel Huryn — Discovery and AI. Also: check that the speakers are your ICP before treating social or listening “insights” as discovery.

Do not fully delegate discovery to AI — listen → summarize → ideate → experiments — or the organization will get experiment lists without understanding the problems.

**Pattern**

1. Manually verify **10–20** raw items yourself (comments, tickets, extracts).
2. Form your own read and intuition.
3. Then scale AI over a larger set (for example ~200) only when the AI summary and your manual sample **match**.
4. Keep AI as support for summarization and ideation after human sense-making, not as the discoverer.

**ICP rule**

Before trusting volume summaries, ask: are these the right people talking? Pawel agrees: if you never look at the raw comments, you miss anonymous users and off-ICP sources. Evidence needs source and identity context, not topics alone.

**Operating rules for agent design**

- Require a human sample gate before agent-generated taxonomies, sentiment, opportunity lists, or experiment backlogs are treated as decision-grade.
- Reject pipelines that hand AI full listen→ideate authority without sampling and ICP/source checks.
- Pair with §9.5: intelligence slots still need human verification before scale.

### 8.7 Package AI as jobs, not tech (Ravi Mehta)

Source: Ravi Mehta — AI Product Strategy. Also: bells-and-whistles AI can backfire — users ask to turn it off.

The biggest red flag in AI strategy is **solutions in search of problems**: exciting AI capability with low engagement means the organization never found the user problem.

Package capabilities as **jobs**, not as “AI.” Users care about the problem they are trying to solve and how easily they can solve it — not whether the feature is AI-powered. Advanced products often barely say “AI” in the interface.

**Example (Descript):** Magical model work under the hood is named as user jobs — **fix eye contact**, **studio sound** — not as AI features.

**Turn-it-off rule**

Bells-and-whistles AI that is not core to the problem can create new user pain. When users ask to turn AI off, treat that as an MVP red flag: the capability was not packaged as a valued job, or non-AI would have been better.

**AI with and without**

Design so core workflows remain usable if AI is disabled, refused, or failing. Optional AI surface area is a feature of product quality, not a failure of ambition.

**Operating rules for agent design**

- Name agents and agent outputs after the user or engineering job they complete, not after the model or tool.
- Reject agent proposals whose primary justification is “we can use AI” without a named problem and job.
- Prefer optional or killable AI surface area until the job is proven; do not force AI into workflows users want without it.
- Ensure non-AI paths exist for critical user and engineering flows (with-and-without).
- Cross-link Dimension 9 (problem-first / dual-track) and Part I §2.2: 10x speed without the right job is not strategic success.

### 8.8 Deepen the product, don't recreate the model (Ravi Mehta)

Source: Ravi Mehta. Cross-link: Dimension 9 deepen-the-product principle.

Agent and AI strategy win condition: **off-the-shelf models** + **unique customer/domain data** + **unique product functionality** (agents using the product like a super-user). Do not invent a proprietary foundation model to “win AI.” Do not ship shallow chat plug-ins without deep product integration.

**Operating rules for agent design**

- Prefer APIs from capable model providers; invest differentiation in data, tools, and product actions agents can call.
- Reject agent roadmaps whose moat is “our fine-tune” without a proprietary-data or product-action thesis.
- Cross-link Dimension 9 platform-ambition and Dimension 11 proprietary/controllable AI for enterprise IP concerns.

---

#### Product discovery practices (§9.9–§9.10)

How teams learn what to build before and while agents ship. Owned thematically by **Dimension 9C (Discovery and dual-track)**; kept here so agent-enabled delivery can apply the methods without mixing them into agent-ops specs.

### 8.9 Ten-by-ten interviews (Ant Murphy)

Source: Ant Murphy — Dual Track (Discovery + Delivery). Also: frame opportunity research as a **T-shape** — broad then deep. Cross-link: Dimension 9 dual-track principle (9C).

Prefer many small interview rounds — **10 rounds of 10 people** — over one giant study of 100. Go **broad and shallow** to gain confidence (days or weeks, not six months), pick something in the **top ~3** opportunities (even if not #1), ship, then learn what number one really is.

First ship is rarely the home run — usually the **third to fifth** iteration. Continuous interviewing keeps idea→impact short; a wrong third-best pick discovered early still beats a perfect ranking discovered late.

**Operating rules for agent-enabled discovery**

- Do not wait for a single large research dump before authorizing agent build work.
- Prefer iterative evidence: small interview batches → decision → ship/agent run → next batch.
- Treat confidence, not exhaustive certainty, as the gate to a first agent-assisted version.

### 8.10 Solution-as-discovery (Ant Murphy)

Source: Ant Murphy — Dual Track (Discovery + Delivery). Also: the solution can be as big a discovery tool as the discovery phase — do not fear building to learn. Cross-link: Dimension 9 dual-track principle (9C) · §9.9.

Problem and solution are **intertwined**. Doing V1 is a way to learn: going deep on a solution can show your opportunity ranking was wrong. There is nothing wrong with learning more about the problem via the solution — avoid a false clean cut of “problem done, then solution.”

**Practice:** Shipping and doing can teach more than research alone in some cases; build when learning requires it, then refine (V2/V3) under dual track.

**Operating rules for agent-enabled discovery**

- Allow agent-assisted V1s that are explicitly labeled learning vehicles, with review and kill criteria.
- Feed what shipping reveals back into opportunity ranking, prompts, and agent scope — do not treat the first agent output as final truth.
- Pair with §9.7 (jobs not tech) and §11.8 (usage audits): solution-as-discovery still requires evidence that the job mattered.

---

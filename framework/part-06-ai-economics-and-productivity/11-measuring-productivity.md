# 11. Measuring the AI Productivity Transformation


The organization needs to understand whether AI actually improves engineering effectiveness.

The objective is not to create pressure around speed. It is to develop a reliable understanding of the value created by AI.

Developers are generally action-oriented, so measurement should be lightweight and integrated into normal workflows wherever possible.

### 10.1 Establish a baseline

Before measuring improvements, understand current performance.

Relevant baseline measures may include:

- Average implementation time.
- Time spent debugging.
- Testing effort.
- Code review effort.
- Rework.
- Lead time.
- Deployment frequency.
- Production incidents.
- Time spent on repetitive tasks.

The baseline is a reference point, not a performance target for individual developers.

### 10.2 Measure AI-assisted work

For selected representative tasks, compare:

- Time without AI.
- Time with AI.
- Time spent preparing context.
- Time spent reviewing AI output.
- Time spent correcting mistakes.
- Total human effort.
- Resulting quality.

A task is not necessarily faster simply because AI generates its first version quickly.

Review, debugging and correction must be included.

### 10.3 Suggested measurement categories

**Delivery**

- Lead time.
- Cycle time.
- Deployment frequency.
- Work completed.

**Quality**

- Defect rates.
- Rework.
- Change failure rate.
- Test effectiveness.

**Operational reliability**

- Incident frequency.
- Time to restore service.
- Availability.
- Recovery success.

**AI effectiveness**

- AI-assisted task completion.
- Review and correction effort.
- Agent reliability.
- Human intervention rate.
- Cost per successful task.

**Business value**

- Customer impact.
- Product improvements.
- Time to deliver valuable capabilities.
- Business outcomes.

### 10.4 Avoid misleading productivity measures

Do not use the following as independent indicators of developer productivity:

- Lines of code.
- Number of commits.
- Number of prompts.
- Number of AI-generated files.
- Number of agents.
- Number of tasks completed without considering quality.

These measures can be useful operational information, but they do not establish actual value.

### 10.5 Continuous evaluation

The organization should regularly ask:

1. Where is AI creating the greatest improvement?
2. Which tasks remain difficult to automate?
3. Where is AI creating additional review effort?
4. Which agents are genuinely useful?
5. Which workflows should be redesigned?
6. Are quality and reliability improving or deteriorating?
7. Is the economic value of AI usage justified?

### 10.6 Thumbs as value signals (Sean Ellis)

Source: Sean Ellis — lightweight value / PMF-style signals.

Capture a lightweight thumbs-up or thumbs-down (or equivalent one-question pulse) **at the moment of use**, not through delayed surveys or mature metric suites alone. The purpose is a real-time signal on whether shipped output actually delivered value to the person who just experienced it.

**No goal attached.** Treat thumbs as a raw honesty signal, not a KPI to hit. Attaching a target (“increase thumbs”) corrupts the pulse. Use the signal to investigate and decide — if an up or down would not change action, do not collect it. Prefer imperfect early signal over slow, heavy measurement loops after ship.

These product value signals complement engineering measures (delivery, quality, AI effectiveness). They do not replace them.

### 10.7 Weekly market-plus-user pulse

Vibe coding makes copying or shipping without grounding easier than ever. That raises disruption risk unless market and user awareness become a **reflex**.

**Weekly cadence (no heavier ritual prescribed)**

Every week:

1. Check what is going on in the **market**.
2. Talk to **users** about what is going on with them.
3. Ask two questions: Are their needs changing with the market? What is the market doing?

Do not expand this into ceremony — keep it a short, recurring pulse that informs prioritization and competitive anti-copy (Dimension 9).

**How this fits measurement**

- Weekly counterpart to thumbs (§11.6): thumbs sense value at the moment of use; this pulse senses whether the problem space and market are shifting.
- Complements feature usage audits (§11.8): usage truth on what shipped; weekly pulse on whether to keep shipping in that direction.
- Pairs with David Pereira’s “never a better shadow”: awareness of the market without panic-copying features.

### 10.8 Feature usage audits (David Pereira)

Source: David Pereira — Outcomes, Health Checks & Differentiation. Also: an activation lens shifts teams from churning output to judging whether solutions were actually valuable.

Leaders reward velocity; more features do not guarantee more value. To break out of the feature factory, create a report of every feature shipped in the last **12–18 months** and ask one question: **how often do people use it?** Often about half are rarely or never used.

**Practice**

1. List features (and AI surfaces) shipped in the last 12–18 months.
2. Measure usage frequency — start with **activation** awareness (many features are never even activated).
3. Then deepen into engagement and retention where needed.
4. Reflect: keep shipping the same way, or change? Run experiments from what the audit shows.
5. Start small; use the audit as truth-seeking, not as blame.

**Activation lens**

Activation awareness moves the team from churning features to judging value. Apply the same audit to AI features and agent-shipped surface area before expanding more AI capability.

**How this fits measurement**

- Complements thumbs (§11.6), weekly market-plus-user pulse (§11.7), and AI productivity categories (§11.3): usage truth after ship, not only delivery speed.
- Ties to Part IV §9.7 (package AI as jobs) and Dimension 9 outcomes: unused AI is not 10x success.
- Revisit at least on a regular cadence when AI shipping speed increases feature volume.

---

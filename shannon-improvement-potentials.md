# Shannon → Usersnap framework · Improvement potentials

**Sources:** [[shannon-endorsed-frameworks]] · [[youtube interviews/README]] · [[framework|AI-Native Engineering Management Framework (v2.0)]]  
**Purpose:** Concrete ways to strengthen v2.0 where Shannon’s YouTube-endorsed product/operating frameworks are absent or only lightly covered.  
**Scope rule:** Every item below must be traceable to Shannon’s CEO YouTube interview notes. Do not list frameworks she did not endorse there (SBI / David D is out of scope here — it lives in [[framework]] Dimension 1 and §8.4 only).  
**Rule:** Improve the engineering framework without turning it into product-process bureaucracy. Keep Shannon’s signals actionable for Dimension owners and the AI Engineering Manager.

---

## How to use this note

For each item:

1. **Shannon idea** — what she already likes or uses (with interview source).
2. **v2.0 gap** — what exists today vs what is missing.
3. **Suggested improvement** — a specific addition or clarification to v2.0 (or a linked companion practice).

Related: [[shannon-endorsed-frameworks]] · [[framework]] · [[youtube interviews/README]]

---

## 1. Ant Murphy — Dual track / de-risk before build

**Shannon idea**

Dual-track discovery↔delivery; favorite framing is de-risk discovery before build; T-shape opportunity research; opportunity backlog; assumptions mapping; interview / prototype / survey / data as 80/20.

**Interview:** [[youtube interviews/2024-anthony-murphy-dual-track]]

**v2.0 gap**

**Partial — dual-track is now named** in Dimension 9 (Dual-track principle, Ant Murphy). Remaining gaps: no explicit **opportunity backlog** or **assumptions-mapping** practice as required artifacts, and no hard cross-link that agent-heavy build must declare discovery status (validated / assumed / skipped with reason).

**Suggested improvement**

- Keep the Dimension 9 dual-track principle; deepen it with minimum artifacts: opportunity backlog, assumptions list, written done bar before agent-heavy build.
- Cross-link Dimension 5 (workflow) and Dimension 8 (Definition of Done): no agent coding sprint without a discovery status (validated / assumed / skipped with reason).
- Optional: name Shannon’s “skip full discovery when small + high confidence” rule next to dual-track (see framework if already added).

---

## 2. Ravi Mehta — AI Maker Matrix

**Shannon idea**

Taste × craft → empower / amplify / delegate; used for Usersnap AI targeting and persona choice.

**Interview:** [[youtube interviews/2024-ravi-mehta-ai-strategy]]

**v2.0 gap**

**Partial — AI Maker Matrix principle is now named** in Dimension 9B (Shannon; Ravi Mehta), including the taste × craft table and archetype gate. Remaining: enforce the gate on every specialized agent brief in Part IV §8.1, and add glossary entries under Part XI if not yet consolidated.

**Suggested improvement**

- Keep Dimension 9B Maker Matrix principle; require every AI product bet and every specialized agent brief to declare primary archetype and UX implication (Part IV §8.1).
- Confirm Part XI glossary includes: AI Maker Matrix, empower / amplify / delegate archetypes.

---

## 3. Ravi Mehta — Product Competency Wheel

**Shannon idea**

Competency Wheel is a favorite tool; already used for Usersnap’s career-path framework.

**Interview:** [[youtube interviews/2024-ravi-mehta-ai-strategy]]

**v2.0 gap**

**Partial — Product Competency Wheel principle is now named** in Dimension 1 (Shannon; Ravi Mehta), with AI-native bands called out. Remaining: map concrete Usersnap engineering levels to the wheel and wire Part VIII player–coach–manager to competency bands explicitly.

**Suggested improvement**

- Keep Dimension 1 Competency Wheel principle; publish the engineering + AI skill map against the wheel.
- Tie player–coach–manager expectations (Part VIII) to competency levels, not only tenure or output.

---

## 4. Ravi Mehta — Disruption / business-model risk + vendor flexibility

**Shannon idea**

Favorite Reforge insight: use case · growth · defensibility · business model, including AI cost; open→close markets; avoid vendor lock-in.

**Interview:** [[youtube interviews/2024-ravi-mehta-ai-strategy]]

**v2.0 gap**

Dimension 10 covers AI investment, tokens, ROI, and build/buy/partner language exists in the glossary, but there is **no explicit disruption-risk checklist** and little on **provider flexibility as strategic policy**.

**Suggested improvement**

- Expand Dimension 10 with an **AI disruption and dependency review**: use case, growth, defensibility, business model, cost model, vendor concentration.
- Mandate **model gateway / abstractability** as an architectural principle (cross-link Dimension 7): no single-provider hard coupling without CEO/EM acknowledgment.
- Add a lightweight quarterly **AI economic and vendor risk** review to Phase 6 measurement (Part VII).

---

## 5. David Pereira — Outcomes over frameworks

**Shannon idea**

Direction before way-of-working; never be a better shadow; product = impact, not project delivery; frameworks serve outcomes.

**Interview:** [[youtube interviews/2024-david-pereira-outcomes-and-templates]]

**v2.0 gap**

Part I principles already stress outcomes over activity and action over unnecessary coordination, but there are **few operational anti-patterns** for process theater (prompt frameworks, agent stacks, meeting/process sprawl without outcome clarity). Competitive anti-copy is absent.

**Suggested improvement**

- Add under Part I or Dimension 9: **Anti-patterns** — AI process theater; shadowing competitors’ features; optimizing tools before naming the outcome.
- Require every new agent, workflow, or standard (Dimensions 5–6) to state the **outcome it exists to improve** and the kill criteria if it does not.
- In Part X success criteria, add an explicit check: “Are we optimizing frameworks/tools more than customer/business outcomes?”

---

## 6. Pawel Huryn — Problem-first discovery + don’t ask permission

**Shannon idea**

Don’t invent AI problems; same discovery whether AI is a candidate solution; don’t ask permission — use surveys, CSAT, bug reports as doors to customer contact.

**Interview:** [[youtube interviews/2024-pawel-huryn-discovery-and-ai]]

**v2.0 gap**

Dimension 9 supports product discovery and customer problems, but **does not authorize or describe proactive customer-contact behavior**. “Don’t invent AI problems” is implied, not operationalized for agent/feature intake.

**Suggested improvement**

- In Dimension 9, add **Discovery intake rule**: AI capability is not a sufficient reason to build; problem importance and context must be stated.
- Add **Customer evidence paths** engineers and PMs may use without waiting for formal permission (surveys, support, CSAT/CES, bug follow-ups) — with privacy/security guardrails from Dimension 11.
- For agent proposals (Dimension 6): reject agents that optimize internal convenience without a named customer or delivery problem.

---

## 7. Ant Murphy / Sean Ellis — Fast value signals

**Shannon idea**

In the Ant dual-track interview she endorses the Sean Ellis test and thumbs up/down as fast value indicators; MVP metrics; measure only what changes action.

**Interview:** [[youtube interviews/2024-anthony-murphy-dual-track]]

**v2.0 gap**

Part VI and Principle 3.5 emphasize outcomes over activity and warn against vanity metrics, but there are **no lightweight product value signals** (PMF one-question, thumbs) for shipped AI features.

**Suggested improvement**

- In Part VI (and Dimension 9), add **Lightweight value signals** for AI features: thumbs / one-question PMF-style where volume allows; action-linked only.
- Pair with AI measurement: include “would we change the feature if this signal moved?” as a required metric design question.
- Keep engineering DORA-style metrics; do not confuse them with product love/value signals — list both explicitly.

---

## Priority order (suggested)

| Priority | Improvement | Why first |
|---|---|---|
| P0 | Dual-track + discovery intake (Ant / Pawel) | Stops AI speed from skipping problem validation |
| P0 | Outcomes anti-patterns (David Pereira) | Prevents framework/agent theater |
| P1 | Maker Matrix archetype gate (Ravi) | Fixes who AI is built for |
| P1 | Disruption + vendor flexibility (Ravi) | Protects cost and lock-in |
| P1 | Lightweight value signals (Ant / Sean Ellis) | Closes product feedback loop after ship |
| P2 | Competency Wheel career mapping (Ravi) | Strengthens Dimension 1 without blocking delivery |

---

## Non-goals

- Do not replace v2.0 with a product-management framework.
- Do not mandate every Shannon guest method as mandatory process.
- Do not add meetings; prefer written gates, checklists, and async standards.
- Do not mix non-YouTube inputs (e.g. David D SBI-N) into this Shannon list.

---

## Done when

- Dimension 9 names dual-track + discovery intake (dual-track principle: **done**; deepen artifacts still open).
- AI bets declare Maker Matrix archetype (Dimension 9B principle: **done**; agent-brief enforcement still open).
- Dimension 10 includes disruption/vendor flexibility review.
- Dimension 1 references Competency Wheel (**done**; detailed level map still open).
- Part I/VI include process-theater anti-patterns and lightweight value signals.
- This note and [[shannon-endorsed-frameworks]] stay limited to YouTube-interview endorsements.

Related: [[shannon-endorsed-frameworks]] · [[framework]] · [[youtube interviews/README]] · [[interviews/third interview/overview|Third interview]]

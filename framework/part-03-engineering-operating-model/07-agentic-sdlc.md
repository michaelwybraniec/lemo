# 7. Agentic Software Development Life Cycle


**Agentic SDLC** is the **delivery element** of this framework: the life cycle every change follows when humans and AI agents share the work.

Dimensions 5 and 8 set *why* workflows and quality matter. Part IV defines *which* agents and skills exist. **§7 defines *how* a change ships** — from written done bar through build, test, merge, promote and observe — without skipping classic engineering phases.

**Agentic Workflow Protocol (AWP)** = the operating habit inside this life cycle: specs · skills · checkpoints · release gates · human approval. Agents accelerate; humans decide.

**Start practical:** [templates/](../templates/README.md) · [worked example](../examples/one-change-through-agentic-sdlc.md) · [promote gate](../templates/promote-gate-checklist.md)

### 7.1 Classic software development life cycle

```mermaid
flowchart LR
  R["Requirements"] --> D["Design"]
  D --> B["Build"]
  B --> T["Test"]
  T --> P["Promote / release"]
  P --> O["Operate · observe · improve"]
  O -.->|"next change"| R
```

| Phase | Plain meaning |
|-------|----------------|
| Requirements | What must be true when done |
| Design | How we will build it |
| Build | Implement |
| Test | Prove it works |
| Promote | Ship to production |
| Operate | Watch cost, failures, quality — feed the next change |

Agentic work **does not skip** these phases. It runs them with AI under human gates.

**Emphasis:** **Test** is not a late phase — it starts with the User Spec (done bar + eval) and continues through test-driven development, automated checks, merge-request review, and the promote gate. Architecture stays **hexagonal** (Dimension 7) so providers and channels are swappable without rewriting the product core.

### 7.2 Agentic software development life cycle

```mermaid
flowchart TB
  subgraph Human["Human governance — Product · Engineering"]
    H1["Outcome + clock"]
    H2["Approve scope"]
    H3["Approve promote"]
  end

  subgraph Agent["AI agents — under protocol"]
    A1["Draft · code · tests · docs"]
    A2["Propose next step"]
  end

  subgraph Gates["Release gates — must pass"]
    G1["Acceptance criteria"]
    G2["Eval · schema · quality"]
    G3["Cost · lag · security"]
    G4["Human sign-off"]
  end

  H1 --> A1
  A1 --> G1
  G1 --> G2
  G2 --> G3
  G3 --> H3
  H3 --> Ship["Production"]
  Ship --> Observe["Observe behaviour · cost · failures"]
  Observe --> H1
  A2 -.->|"only after gate / ask"| H2
```

| Classic phase | Agentic twist |
|---------------|---------------|
| Requirements | **User Spec** + product backlog — written done bar before agents code |
| Design | Specs / skills / architecture notes agents must follow |
| Build | Agents + engineers implement **one task** at a time |
| Test | **Test-driven development** + automated suite + **AI output eval** |
| Promote | **Manual merge request** + promote gate (eval / cost / security) |
| Operate | Dashboards: cost, lag, failure, quality — next bet from evidence |

**Rules that keep agentic work shippable**

- One PRIMARY outcome at a time.
- Update → commit → next — no “build everything, one commit at the end.”
- Agents never override Product or Engineering on product bets or promote decisions.
- Unclear scope → ask; never assume.
- Exploration stays timeboxed; kill or widen with a written rule.
- **No merge without human review** — agents open the request; humans approve.

### 7.3 User Spec

**User Spec** = the short contract before coding: problem, done bar, non-goals, clock, eval checks. Product owns the bet; engineering turns it into an executable slice. Skills / agents that implement slices are defined and graduated in Part IV §9.1–§9.3a.

| Field | What it covers |
|-------|----------------|
| **Problem** | User pain / job to be done |
| **In scope / out of scope** | Explicit boundaries |
| **Done** | Production + checks (tests, eval, observability) |
| **Clock** | Hard timebox; stop exploring when it ends |
| **Eval / tests** | What must pass before promote |
| **Owner** | Delivery · Product · named engineer per slice |
| **Parked** | Explicitly deferred work |

**One User Spec = one PRIMARY**, not a laundry list of every AI surface.

### 7.4 Testing (first-class)

Testing is how delivery stays honest when agents write a lot of code.

| Kind | What it protects |
|------|------------------|
| **Unit** | Domain rules without network |
| **Integration** | Adapters + pipeline wiring |
| **Eval (AI contract)** | Model output quality against frozen cases |
| **Smoke / exploratory** | Gaps automation misses |

**Agentic rule:** agents may draft tests; **failing tests block the merge request**. Green tests + green eval are required before promote — “looks good in chat” is not a test.

**Test-driven development:** Red (failing test / eval from User Spec) → Green (minimal code) → Refactor (keep tests green). For AI surfaces, “test first” often means **eval case + schema fixture first**, then prompt / worker code.

### 7.5 Hexagonal boundaries on the delivery path

Keep the **product core** independent of vendors and model providers. New vendor glue stays in adapters; eval tests target core rules (schema, fidelity, refuse-to-ship). See Dimension 7 for the architecture principle; §7 requires agents to respect it on every change.

### 7.6 Branch management · merge requests · promote

```mermaid
flowchart LR
  main["main<br/>always releasable"] --> br["short-lived branch<br/>one task / slice"]
  br --> local["Commit often<br/>tests green locally"]
  local --> mr["Merge request<br/>HUMAN review required"]
  mr --> ci["Automated checks<br/>unit · integration · eval"]
  ci --> merge["Merge to main"]
  merge --> promo["Promote gate<br/>staging → production"]
```

| Practice | Default |
|----------|---------|
| **Branch** | Short-lived from `main`; one task or thin slice; delete after merge |
| **Commits** | Small, frequent; agents do not batch a whole programme into one commit |
| **Merge request** | **Mandatory human review** — even if an agent opened it |
| **Checks** | Lint/typecheck · unit · integration · eval subset · security defaults |
| **Merge** | **No merge on red** |
| **Promote** | Separate from merge: production needs eval + cost + security green |

**Manual merge request = the human gate for code.**  
**Promote gate = the human + automated gate for AI quality and cost.**  
Agents accelerate both; they skip neither.

### 7.7 Lightweight delivery bar

Beyond testing, hexagonal design, and merge requests — keep the bar light unless risk demands more:

| Practice | Why |
|----------|-----|
| **Definition of done** | User Spec checklist on every card |
| **Observability** | Cost, lag, failure, quality visible |
| **Feature flags / gradual rollout** | Ship dark; open when eval green |
| **Rollback story** | Prompt + model version recoverable |
| **Secrets & access defaults** | No keys in repo; least privilege |
| **Incident / lights-on cap** | Protect PRIMARY capacity |
| **Docs as you ship** | Short playbook, not a wiki novel |

**Deliberately light by default:** long-lived release trains, multi-environment ceremony, separate QA department, git-flow sprawl.

### 7.8 Full picture · one change through the life cycle

```mermaid
flowchart TB
  subgraph Delivery["Agentic delivery"]
    US["User Spec + clock"]
    EB["Engineering board<br/>PRIMARY + capped lights-on"]
    AWP["Agentic loop<br/>TDD → build → checks → MR → next"]
    PG["Promote gate<br/>eval · cost · access"]
  end

  Product["Product bets · backlog"] --> US
  US --> EB
  EB --> AWP
  AWP --> PG
  PG --> Live["Production"]
  Live --> Observe["Observe · cost · quality"]
  Observe --> Product
```

| Layer | What |
|-------|------|
| **Bets** | What customers get; what parks |
| **User Spec** | Done bar, clock, eval, non-goals |
| **Agentic delivery** | Test-driven slices · hexagonal core · short branches |
| **Merge request** | Human review; tests + eval green; no agent self-merge |
| **Promote gate** | Eval, cost, security |
| **Observe** | Numbers feed the next User Spec |

Cross-links: Dimension 5 (workflow) · Dimension 7 (architecture) · Dimension 8 (excellence) · Part IV §9 (agents / skills) · Part V (incidents when promote fails in production).

### 7.9 Non-goals

- Agents shipping without a promote gate or human merge review.
- User Spec that lists every AI surface at once.
- Agentic “lab” beside product delivery.
- Skipping eval because an agent “looked good.”
- Vendor logic in the domain core.
- Long-lived branches / git-flow sprawl on a small team.

---

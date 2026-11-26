# Software development life cycle · Agentic SDLC · Usersnap shape

Shareable view of how Michael would run delivery for Usersnap AI: classic life cycle → **Agentic software development life cycle** (human + AI under gates) → what that looks like on Connect → Understand → Build.

**Agentic Workflow Protocol (AWP)** = Michael’s method: specs · skills · checkpoints · release gates · human approval. Agents accelerate; humans decide.

Related: [[managing framework/framework|Engineering framework v2.0]] (§8.1–§8.3a skill packaging · graduation · trajectory eval) · [[team-operating-model]] · [[one-year-roadmap]] · [[risk-analysis]] · [[role-brief]]

---

## 1. Classic software development life cycle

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

Same loop whether the team is waterfall or iterative — agentic work **does not skip** these phases; it runs them with AI under human gates.

**Emphasis for Usersnap:** **Test** is not a late phase — it starts with the User Spec (done bar + eval) and continues through **test-driven development**, automated checks, **merge request** review, and the promote gate. Architecture stays **hexagonal** so AI providers and channels are swappable without rewriting the product core.

---

## 2. Agentic software development life cycle

```mermaid
flowchart TB
  subgraph Human["Human governance — Shannon / Product · Michael"]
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
    G2["Eval · schema · quotes"]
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
| Requirements | **User Spec** + Product backlog — written done bar before agents code |
| Design | Specs / skills / architecture notes agents must follow |
| Build | Agents + engineers implement **one task** at a time |
| Test | **Test-driven development** + automated suite + **AI output eval** (quotes, schema, refuse bad upstream) |
| Promote | **Manual merge request** + promote gate (eval / cost / security) |
| Operate | Dashboards: cost, lag, failure, quality — next bet from evidence |

**Rules that keep agentic work shippable**

- One PRIMARY outcome at a time (see [[team-operating-model]])  
- Update → commit → next — no “build everything, one commit at the end”  
- Agents never override Shannon / Michael on product or promote decisions  
- Unclear scope → ask; never assume  
- Exploration stays timeboxed; kill or widen with a written rule  
- **No merge without human review** — agents open the request; humans approve  

---

## 3. Testing (first-class)

Testing is how delivery stays honest when agents write a lot of code.

```mermaid
flowchart TB
  subgraph Pyramid["Test pyramid — Usersnap AI path"]
    U["Unit<br/>pure domain rules<br/>schema · quote match helpers"]
    I["Integration<br/>worker · queue · store<br/>provider adapters"]
    E["Eval / contract<br/>frozen transcripts<br/>schema + quote substring"]
    S["Smoke / manual<br/>thin — only what automation cannot"]
  end

  U --> I --> E --> S
```

| Kind | What it protects | Example on Channels extract |
|------|------------------|-----------------------------|
| **Unit** | Domain rules without network | Quote must be substring of source; schema rejects missing fields |
| **Integration** | Adapters + pipeline wiring | Ingest → worker → validate → store with fake provider |
| **Eval (AI contract)** | Model output quality | Frozen transcript set; category + quote scores must pass |
| **Smoke / exploratory** | Gaps automation misses | One Gong / Intercom path in a staging tenant |

**Agentic rule:** agents may draft tests; **failing tests block the merge request**. Green tests + green eval are required before promote — “looks good in chat” is not a test.

### Test-driven development (TDD)

```mermaid
flowchart LR
  R["Red<br/>write failing test<br/>from User Spec"] --> G["Green<br/>minimal code<br/>to pass"]
  G --> B["Refactor<br/>keep tests green"]
  B --> R
```

| Step | Michael / team habit |
|------|----------------------|
| **Red** | From User Spec acceptance → write the test / eval case first |
| **Green** | Implement the smallest change (human or agent) that passes |
| **Refactor** | Clean structure; hexagonal boundaries stay clear; tests stay green |

For AI surfaces: the “test first” often means **eval case + schema fixture first**, then the prompt / worker code.

---

## 4. Hexagonal architecture (ports & adapters)

Keeps the **product core** independent of Gong, Intercom, OpenAI, etc. — so multi-provider and channel swaps do not rewrite business rules.

```mermaid
flowchart TB
  subgraph Outside["Outside world"]
    CH["Channels<br/>Gong · Intercom · Zoom"]
    LLM["Language-model providers"]
    UI["Product UI / MCP tools"]
    DB["Evidence store"]
  end

  subgraph Adapters["Adapters"]
    A1["Channel adapters"]
    A2["Model adapters"]
    A3["API / tool adapters"]
    A4["Persistence adapter"]
  end

  subgraph Core["Domain core — no vendor lock"]
    D1["Extract · validate schema"]
    D2["Quote / evidence rules"]
    D3["Promote / refuse rules"]
    D4["Cost / version logging"]
  end

  CH --> A1 --> D1
  LLM --> A2 --> D1
  D1 --> D2 --> D3
  D3 --> A4 --> DB
  D3 --> A3 --> UI
```

| Hexagonal idea | Usersnap meaning |
|----------------|------------------|
| **Core** | Schema, quote fidelity, refuse-to-ship, scoring-input contracts |
| **Ports** | “Extract this transcript”, “call a model”, “store evidence” |
| **Adapters** | Gong/Intercom clients, provider SDKs, HTTP, MCP tools |
| **Why it matters** | Q3 multi-provider / failover changes **adapters**, not the trust rules |

Agents must respect the core: new vendor glue stays in adapters; eval tests target the core rules.

---

## 5. Branch management · merge requests · promote

```mermaid
flowchart LR
  main["main<br/>always releasable"] --> br["short-lived branch<br/>one task / slice"]
  br --> local["Commit often<br/>tests green locally"]
  local --> mr["Merge request<br/>HUMAN review required"]
  mr --> ci["Automated checks<br/>unit · integration · eval"]
  ci --> merge["Merge to main"]
  merge --> promo["Promote gate<br/>staging → production"]
```

| Practice | Default for ~3 engineers |
|----------|---------------------------|
| **Branch** | Short-lived from `main`; one task or thin slice; delete after merge |
| **Naming** | `feat/extract-quote-check`, `fix/…` — ties to board task |
| **Commits** | Small, frequent; reference task id; agents do not batch a whole programme into one commit |
| **Merge request** | **Mandatory human review** (Michael or peer) — even if an agent opened it |
| **Checks on the request** | Lint/typecheck · unit · integration · eval subset · security defaults |
| **Merge** | Squash or clean history OK; **no merge on red** |
| **Promote** | Separate from merge: production promote needs schema + quote + cost green |
| **Hotfix** | Same path, tighter clock; still needs review unless Shannon agrees a break-glass rule |

**Manual merge request = the human gate for code.**  
**Promote gate = the human + automated gate for AI quality and cost.**  
Agents accelerate both sides; they do not skip either.

### What the reviewer checks on a merge request

| Check | Red flag |
|-------|----------|
| Tests / eval added or updated with the behaviour | Code with no proof |
| Hexagonal boundary respected | Vendor logic leaking into domain core |
| Prompt / model version logged when AI path changes | Unrollbackable change |
| Cost or failure observability touched when needed | Blind ship |
| Scope matches User Spec | Second AI surface sneaking in |
| Security / access defaults | Open by accident |

---

## 6. What else belongs on a three-person bar

Beyond testing, hexagonal design, and merge requests — keep this **light**:

| Practice | Why |
|----------|-----|
| **Definition of done** | User Spec checklist on every card |
| **Observability** | Cost, lag, failure, quality weekly — JD bar |
| **Feature flags / gradual rollout** | Ship dark; open when eval green |
| **Rollback story** | Prompt + model version → one-click narrative |
| **Secrets & access defaults** | No keys in repo; least privilege |
| **Pair / player-coach review** | Michael on hard path; teach the gate |
| **Incident / keep-the-lights-on cap** | Protect PRIMARY capacity |
| **Docs as you ship** | Short playbook, not a wiki novel |

**Deliberately light (unless Shannon wants heavier):** long-lived release trains, multi-environment ceremony, separate QA department, git-flow with develop/release/hotfix sprawl.

---

## 7. What a User Spec looks like (Usersnap)

**User Spec** = the short contract before coding: problem, done bar, non-goals, clock, eval checks. Product owns the bet; Michael turns it into an executable engineering slice. Skills / agents that implement slices of this spec are defined and graduated in [[managing framework/framework|framework]] §8.1–§8.3a.

```mermaid
flowchart TB
  subgraph UserSpec["User Spec — one page"]
    US1["Problem / user pain"]
    US2["In scope · out of scope"]
    US3["Done = production + checks"]
    US4["Clock / timebox"]
    US5["Eval: schema · quotes · cost"]
    US6["Owner · risks · parked items"]
  end

  UserSpec --> EngBoard["Engineering board<br/>PRIMARY slices"]
  EngBoard --> Agents["Agents + engineers<br/>task by task"]
  Agents --> Gate["Promote gate"]
  Gate --> Live["Live on Connect / Understand / Build"]
```

### Example — Channels extract (default first ship)

| Field | Example content |
|-------|-----------------|
| **Problem** | Calls / Intercom land as messy text; PMs need structured feedback + real quotes |
| **In scope** | Ingest → extract → schema validate → quote check → evidence store for Gong / Intercom |
| **Out of scope** | Taxonomy rebuild · Opportunities model · report/chat exit-beta · Claude/Cursor tools harden |
| **Done** | In production; schema-valid items; quote substring pass on frozen eval set; weekly cost/lag visible; tests + eval green on merge |
| **Clock** | Hard end date; stop exploring when the clock ends |
| **Eval / tests** | Category agreement · quote match · refuse invent quotes · unit + integration on the pipeline |
| **Owner** | Michael (delivery) · Product (priority) · named engineer per slice |
| **Parked** | Sentiment build · hypotheses build · second AI programme |

Same template for taxonomy quality, Opportunities scoring inputs, or Claude/Cursor tools — **one User Spec = one PRIMARY**, not a laundry list.

---

## 8. Usersnap’s Agentic SDLC (full picture)

```mermaid
flowchart TB
  subgraph Product_loop["Usersnap product loop"]
    C["Connect<br/>Channels extract"]
    U["Understand<br/>taxonomy · sentiment"]
    B["Build<br/>hypotheses · Opportunities"]
    E["Engage<br/>replies · announcements"]
  end

  subgraph Delivery["Michael · delivery + bar"]
    US["User Spec + clock"]
    EB["Engineering board<br/>PRIMARY + capped lights-on"]
    AWP["Agentic loop<br/>TDD → build → checks → merge request → next"]
    PG["Promote gate<br/>schema · quotes · cost · access"]
  end

  Shannon["Shannon<br/>bets · trade-offs"] --> US
  Product["Product backlog"] --> US
  US --> EB
  EB --> AWP
  AWP --> PG
  PG --> C
  PG --> U
  PG --> B
  C --> Observe["Observe<br/>cost · quality · junk topics"]
  U --> Observe
  B --> Observe
  Observe --> Shannon
```

| Layer | Who | What |
|-------|-----|------|
| **Bets** | Shannon / Product | What customers get; what parks |
| **User Spec** | Product + Michael | Done bar, clock, eval, non-goals |
| **Agentic delivery** | Michael + ~3 engineers + agents | Test-driven slices · hexagonal core · short branches |
| **Merge request** | Human review required | Tests + eval green; no agent self-merge |
| **Promote gate** | Michael owns; teammates run | Schema, quotes, cost, security |
| **Product surfaces** | Live AI on Connect → Understand → Build | Evidence before tickets; grounded decisions |
| **Observe** | Whole team | Numbers feed the next User Spec |

---

## 9. One change through the life cycle (story)

```mermaid
sequenceDiagram
  participant S as Shannon / Product
  participant M as Michael
  participant T as Engineers + agents
  participant MR as Merge request
  participant G as Promote gate
  participant P as Production

  S->>M: Bet + priority (e.g. Channels extract)
  M->>S: User Spec draft — done bar, clock, park list
  S->>M: Approve clock / swap if needed
  M->>T: Slice PRIMARY on engineering board
  loop Each task
    T->>T: Red test / eval first
    T->>T: Green implementation on short branch
    T->>MR: Open merge request
    M->>MR: Human review — hexagonal + tests
    MR->>T: Merge to main when green
  end
  T->>G: Ready to promote
  G->>G: Schema · quotes · cost · version log
  alt Gate green
    G->>P: Ship
    P->>M: Weekly cost / quality
    M->>S: Evidence for next bet
  else Gate red
    G->>T: Refuse · fix · re-run
  end
```

---

## 10. How this maps to the first year

| Quarter focus | User Spec emphasis | Gate emphasis |
|---------------|--------------------|---------------|
| **Q1** | One extract (or taxonomy) ship | Quote + schema + cost visible |
| **Q2** | Promote playbook + Opportunities input contract | Blocking eval; refuse bad upstream |
| **Q3** | Scale path + one stretch | Latency/cost targets; re-eval after provider change |
| **Q4** | Playbook teammates can run; one next bet | Graduate or keep beta on numbers |

Detail: [[one-year-roadmap]] · risks: [[risk-analysis]]

---

## 11. What Michael says in the room

- Classic life cycle stays; agents sit **inside** it under gates — not instead of it.  
- **Testing first:** test-driven development + AI eval cases; merge stays red until proof exists.  
- **Hexagonal core:** trust rules (schema, quotes, refuse) stay vendor-free; adapters swap for Gong / models.  
- **Manual merge request:** humans review; agents do not self-merge. Short-lived branches off `main`.  
- **User Spec** before code: done bar, clock, park list.  
- Delivery ownership: board, rhythm, promote rules — Product owns the backlog bet.  
- Agentic Workflow Protocol habits (specs, skills, checkpoints, release gates) keep exploration shippable on a three-person team.  

---

## Non-goals

- Agents shipping without a promote gate or human merge review  
- User Spec that lists every AI surface at once  
- Agentic “lab” beside product delivery  
- Skipping eval because an agent “looked good”  
- Vendor logic in the domain core  
- Long-lived branches / git-flow sprawl on a three-person team  

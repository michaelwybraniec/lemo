# Framework map and visual maps


```mermaid
flowchart LR
  subgraph Dimensions["Twelve Dimensions"]
    direction TB
    D1["1. People, Growth and Performance"] --> D2["2. Roles, Responsibilities and Collaboration"]
    D2 --> D3["3. Change Management and Organizational Evolution"]
    D3 --> D4["4. AI Enablement and Adoption"]
    D4 --> D5["5. Workflow Transformation and Agentic Engineering"]
    D5 --> D6["6. Agent Strategy and Governance"]
    D6 --> D7["7. Architecture and Engineering Platform"]
    D7 --> D8["8. Engineering Excellence and Delivery"]
    D8 --> D9["9. Business Alignment and Strategic Direction"]
    D9 --> D10["10. AI Investment and Cost Management"]
    D10 --> D11["11. Security, Privacy and Responsible AI"]
    D11 --> D12["12. Technical Operations and Service Ownership"]
  end

  subgraph Phases["Implementation Phases"]
    direction LR
    P1["Phase 1<br/>Understand current state"] --> P2["Phase 2<br/>Strategic alignment"]
    P2 --> P3["Phase 3<br/>Engineering standards"]
    P3 --> P4["Phase 4<br/>Agent strategy"]
    P4 --> P5["Phase 5<br/>Operational readiness"]
    P5 --> P6["Phase 6<br/>Measure and improve"]
    P6 --> P7["Phase 7<br/>Continuous evolution"]
  end

  Dimensions --> Phases
```

## Visual Maps

### Dimensions mind map

```mermaid
mindmap
  root((Framework))
    DIMENSION 1 — People, Growth and Performance
    DIMENSION 2 — Roles, Responsibilities and Collaboration
    DIMENSION 3 — Change Management and Organizational Evolution
    DIMENSION 4 — AI Enablement and Adoption
    DIMENSION 5 — Workflow Transformation and Agentic Engineering
    DIMENSION 6 — Agent Strategy and Governance
    DIMENSION 7 — Architecture and Engineering Platform
    DIMENSION 8 — Engineering Excellence and Delivery
    DIMENSION 9 — Business Alignment and Strategic Direction
    DIMENSION 10 — AI Investment and Cost Management
    DIMENSION 11 — Security, Privacy and Responsible AI
    DIMENSION 12 — Technical Operations and Service Ownership
```

### Phases timeline

Related Dimensions under each Phase are inferred from that Phase’s activities in Part VII.

```mermaid
flowchart LR
  P1["Phase 1 — Understand the current state"] --> P2["Phase 2 — Establish strategic alignment"]
  P2 --> P3["Phase 3 — Define engineering standards"]
  P3 --> P4["Phase 4 — Establish agent strategy"]
  P4 --> P5["Phase 5 — Introduce operational readiness"]
  P5 --> P6["Phase 6 — Measure and improve"]
  P6 --> P7["Phase 7 — Continuous evolution"]

  P1 --- P1D4["DIMENSION 4 — AI Enablement and Adoption"]
  P1 --- P1D7["DIMENSION 7 — Architecture and Engineering Platform"]
  P1 --- P1D8["DIMENSION 8 — Engineering Excellence and Delivery"]
  P1 --- P1D10["DIMENSION 10 — AI Investment and Cost Management"]
  P1 --- P1D12["DIMENSION 12 — Technical Operations and Service Ownership"]

  P2 --- P2D2["DIMENSION 2 — Roles, Responsibilities and Collaboration"]
  P2 --- P2D7["DIMENSION 7 — Architecture and Engineering Platform"]
  P2 --- P2D8["DIMENSION 8 — Engineering Excellence and Delivery"]
  P2 --- P2D9["DIMENSION 9 — Business Alignment and Strategic Direction"]
  P2 --- P2D10["DIMENSION 10 — AI Investment and Cost Management"]

  P3 --- P3D7["DIMENSION 7 — Architecture and Engineering Platform"]
  P3 --- P3D8["DIMENSION 8 — Engineering Excellence and Delivery"]

  P4 --- P4D2["DIMENSION 2 — Roles, Responsibilities and Collaboration"]
  P4 --- P4D5["DIMENSION 5 — Workflow Transformation and Agentic Engineering"]
  P4 --- P4D6["DIMENSION 6 — Agent Strategy and Governance"]
  P4 --- P4D11["DIMENSION 11 — Security, Privacy and Responsible AI"]

  P5 --- P5D12["DIMENSION 12 — Technical Operations and Service Ownership"]

  P6 --- P6D6["DIMENSION 6 — Agent Strategy and Governance"]
  P6 --- P6D8["DIMENSION 8 — Engineering Excellence and Delivery"]
  P6 --- P6D10["DIMENSION 10 — AI Investment and Cost Management"]
  P6 --- P6D12["DIMENSION 12 — Technical Operations and Service Ownership"]

  P7 --- P7D1["DIMENSION 1 — People, Growth and Performance"]
  P7 --- P7D3["DIMENSION 3 — Change Management and Organizational Evolution"]
  P7 --- P7D4["DIMENSION 4 — AI Enablement and Adoption"]
  P7 --- P7D5["DIMENSION 5 — Workflow Transformation and Agentic Engineering"]
  P7 --- P7D6["DIMENSION 6 — Agent Strategy and Governance"]
  P7 --- P7D12["DIMENSION 12 — Technical Operations and Service Ownership"]
```

```framework-map-relations
# phase -> related dimension numbers
1: 4, 7, 8, 10, 12
2: 2, 7, 8, 9, 10
3: 7, 8
4: 2, 5, 6, 11
5: 12
6: 6, 8, 10, 12
7: 1, 3, 4, 5, 6, 12
```

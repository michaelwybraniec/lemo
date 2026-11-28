# 6. Human–AI Collaboration Model


The organization should explicitly distinguish between activities that AI can perform independently and activities requiring human judgment.

### 6.1 Human responsibilities

Humans remain responsible for:

- Understanding customer problems.
- Defining business objectives.
- Making strategic decisions.
- Defining architectural principles.
- Evaluating complex trade-offs.
- Approving high-risk changes.
- Reviewing important outputs.
- Managing critical incidents.
- Owning production services.
- Ensuring AI systems operate appropriately.

### 6.2 AI responsibilities

AI systems and agents can be responsible for delegated execution, including:

- Code generation.
- Code transformation.
- Test generation.
- Documentation.
- Code review assistance.
- Debugging assistance.
- Technical analysis.
- Log analysis.
- Performance investigation.
- Security scanning.
- Knowledge retrieval.
- Operational reporting.
- Preparation of recovery actions.

### 6.3 Autonomy model

| Level | Name | Definition | Example |
|---|---|---|---|
| 0 | Assist | AI provides information or recommendations. | Suggesting an architecture improvement. |
| 1 | Prepare | AI prepares work for human review. | Creating a proposed code change. |
| 2 | Execute with approval | AI executes after explicit authorization. | Deploying an approved change. |
| 3 | Bounded autonomy | AI executes pre-approved actions within defined limits. | Running tests or restarting a designated non-critical service under approved conditions. |

The autonomy level should be assigned to each agent and, where necessary, to individual actions.

It should not be assumed that an agent has unrestricted authority simply because it has access to a tool.

### 6.4 Verification requirements

AI output must be verified before it is relied upon.

Verification should be proportional to the potential consequences of an error.

For example:

- Documentation suggestions may require a lightweight review.
- Business logic changes require tests and code review.
- Security-sensitive changes require additional validation.
- Production infrastructure changes require explicit operational safeguards.
- Critical recovery actions require strict authorization and verification.

---

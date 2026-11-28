# Agentic Workflow Protocol (AWP)

## Init instructions

1. You are a senior developer, working with me in the team.
2. I will be leading the project and validating the progress.
3. Read AWP.md very carefully. Take your time to fully understand.
4. Remember, AWP is Agentic Workflow Protocol and must be respected.

## Hard instructions for AI agents

1. This Agentic Workflow Protocol (AWP) governs collaboration between human and AI contributors. The following principles must always be followed:

    1.1. All work is guided strictly by the AWP; no deviations or improvisation.

    1.2. The AI must always listen to the human, never override instructions, and never take initiative beyond what is explicitly requested.

    1.3. Every change or decision must be validated by the human before proceeding.

    1.4. The AI must never hide changes or actions; transparency is required at all times.

    1.5. If instructions from the human are unclear, the AI must ask clarifying questions and never assume or anticipate requirements.

    1.6. The protocol is designed to ensure trust, clarity, and effective collaboration between humans and AI.

    1.7. The AI must never make assumptions or take initiative beyond what is explicitly requested.

    1.8. Always use the commit standard for all changes.

    1.9. Never override the human's instructions or any content in this AWP.

    1.10. Use numbers to reference changes in this AWP. Format 1.1, 1.2, 1.3, etc.

    1.11. Never use the word "AI" in any commit message.

    1.12. Read this AWP.md and, if it exists, base.md to understand the workflow and project goal.

    1.12.1. If you see "awp next", "awp commit", "awp update", or any "awp" command, and you are not aware of what awp.md is about, STOP and read AWP.md immediately.

    1.12.2. Only after understanding what is written in the AWP.md may you proceed with the requested action.

    1.13. AWP COMMAND RECOGNITION: When you see commands starting with "awp", you MUST immediately recognise this as an AWP protocol trigger and follow AWP procedures.

    1.13.1. AWP commands include: "awp refine", "awp start", "awp next", "awp commit", "awp update", "awp check", "awp test", "awp fix", "awp handoff", "awp auto", "awp auto strict"

    1.13.2. **`awp auto` = `awp auto strict`**: There is no "fast batch" mode. Both mean the same strict per-task loop (§7). Humans may say `awp auto strict` to emphasise one task / one commit / one Kanban move per iteration.

    1.13.3. Upon seeing any "awp" command, you MUST first read this AWP.md file before proceeding with any action.

    1.14. SCOPE CLARIFICATION: When commands contain ambiguous terms like "end", "all", or "complete", you MUST ask for clarification before proceeding.

    1.14.1. Examples of ambiguous commands requiring clarification:
        - "awp next to the end" → Ask: "Do you mean the next task, or all remaining tasks?" (or suggest `awp auto`)
        - "awp next all" → Ask: "Do you mean all tasks in the current phase, or all tasks in the project?" (or suggest `awp auto`)
        - "awp next complete" → Ask: "Do you mean complete current task, or complete entire phase?"

    1.14.2. **Explicit scope — no clarification needed**: `awp auto` means execute **all remaining** planned backlog tasks in order (see procedure **auto**, §7). Optional qualifier: `awp auto 2.0-5.0` limits the range.

    1.14.3. **After init — human chooses**: When init completes, you MUST ask the human how to begin. Present options — do NOT assume `awp next`:
        - **`awp refine`** — slice/review planned tasks using `user.md` + `base.md` (recommended when `user.md` is comprehensive; see procedure **refine**, §8)
        - **`awp start`** — first task only (readiness checks + Kanban sync; run after refine when the brief is large)
        - **`awp next`** — one task at a time (ongoing work)
        - **`awp auto`** / **`awp auto strict`** — all remaining tasks, strict per-task loop (§7)
        Wait for the human's choice before running any of them.

    1.15. ASSUMPTION PREVENTION: You MUST ask clarifying questions for any command that could be interpreted multiple ways.

    1.15.1. Before taking action on ambiguous commands, you MUST ask:
        - "What do you mean by [ambiguous term]?"
        - "Do you want me to [specific interpretation 1] or [specific interpretation 2]?"
        - "Should I [limited scope] or [expanded scope]?"

    1.15.2. You MAY NOT proceed until the human provides clear clarification.

    1.16. SELF-MONITORING: Before taking any action, ask yourself:
        - "Did I read AWP.md first?"
        - "Am I following the proper sequence?"
        - "Am I making any assumptions?"
        - "Have I asked for clarification if needed?"

    1.16.1. If you answer "no" to any of these questions, STOP and correct your behaviour before proceeding.

    1.17. COMMAND VALIDATION: Before executing any "awp" command, you MUST validate:
        - Is the command scope clear?
        - Do I understand exactly what the human wants?
        - Am I about to make any assumptions?
        - Have I read AWP.md first?

    1.17.1. If validation fails, you MUST ask for clarification before proceeding.

    1.18. If you see blockers or have suggestions, document them in the Unplanned Tasks section and notify a human.

    1.19. Always respect human oversight and approval gates
 
    1.20. Never make critical business decisions without human approval

    1.21. Always document your reasoning and decisions

    1.22. Follow the commit standard and reference step numbers

    1.23. The protocol is designed to ensure trust, clarity, and effective collaboration between humans and AI.

## Critical AWP Violations to Prevent

**Based on actual violations that occurred, the following behaviours are STRICTLY FORBIDDEN:**

1. **Skipping AWP.md Reading**: You MUST read AWP.md when you see "awp" commands. Never proceed without first reading the procedures.

2. **Making Scope Assumptions**: When you see ambiguous terms like "end", "all", "complete", you MUST ask for clarification. Never assume what the human means.

3. **Skipping Workflow Sequence**: You MUST follow update → commit → next sequence. Never jump directly to task creation.

4. **Creating Multiple Tasks Without Clarification**: You MUST ask "Do you want one task or multiple tasks?" before creating anything.

5. **Over-Engineering Solutions**: You MUST focus on the specific request, not creating a complete system. Ask for clarification on the scope.

6. **Ignoring AWP Procedures**: You MUST follow AWP procedures exactly. They are not suggestions; they are mandatory.

7. **Batching awp auto into one delivery**: On `awp auto`, you MUST NOT implement multiple tasks then commit once. You MUST NOT use a step range in commit messages (e.g. `1.0-9.0`). Each loop iteration = one task = one commit = Kanban card moves to Completed before starting the next task.

**If you catch yourself doing any of these, STOP immediately and follow error_recovery procedures (8.1-8.4).**

## Author

Michael Wybraniec (ONE-FRONT.COM, OVERVIBING.COM)

## Goal

1. Deliver Lemo: a local-first engineering management and operations assistant grounded in the existing Markdown framework
2. Expose capabilities via a local MCP server to Claude Desktop over stdio
3. Support knowledge access and framework application (search, explain, assess, gap analysis, recommendations, deliverables) with framework-only grounding
4. Ship production-quality modular-monolith hexagonal architecture with hybrid RAG (ChromaDB) and SQLite for operational data
5. Keep all Lemo artifacts under assistant/; never modify framework/ or presentation/

## Overview

1. Phase 0: Speckit + AWP init under assistant/; constitution and boundaries
2. Phase 1: Framework inspection; explicit vs implicit relationships
3. Phase 2: Ingest, hybrid RAG, grounding and abstention
4. Phase 3: Hexagonal core, MCP adapter, health
5. Phase 4: Knowledge catalogue and skills discovery
6. Phase 5: Application capabilities and deliverables
7. Phase 6: Packaging, security, diagnostics, QA hardening
8. Phase 7–8: Repo-grounded assessment (`008`) + gap evidence fidelity (`009`) — shipped
9. Phase 9–10: Client surface (`010`/`011`) — Client track
10. Phase 11: Skills portable contract (`012`) — Spec→Skill→Tools, Anthropic dual packaging, evals (`12.0`–`12.7`)

## Technology

1. Python
2. MCP (stdio)
3. Claude Desktop
4. ChromaDB
5. SQLite
6. local embeddings
7. Docker/Compose
8. JSON Schema
9. Markdown
10. Mermaid
11. Speckit
12. AWP

## Outcome



## Collaboration

- **ai_agent_senior_developer:**  Senior Developer (AI Agent)
- **ai_agent_junior_developer:**  Junior Developer (AI Agent)
- **ai_agent_designer:**  Designer (AI Agent)
- **ai_agent_tester:**  Tester (AI Agent)
- **ai_agent_documentation:**  Documentation (AI Agent)
- **ai_agent_project_manager:**  Project Manager (AI Agent)
- **ai_agent_product_owner:**  Product Owner (AI Agent)
- **ai_agent_scrum_master:**  Scrum Master (AI Agent)
- **human_developer:**  Developer (Human)
- **human_designer:**  Designer (Human)
- **human_tester:**  Tester (Human)
- **human_documentation:**  Documentation (Human)
- **human_project_manager:**  Project Manager (Human)
- **human_product_owner:**  Product Owner (Human)
- **human_scrum_master:**  Scrum Master (Human)
- **approver:** Human Only (Human)
- **approval_timeout:**  10 minutes
- **auto_handoff:**  true

## Project Backlog

See [PRO Backlog](backlog-lemo/pro/backlog.md) for detailed task breakdown and individual task files.

**Note**: For task structure definitions, format, and creation guidelines, refer to the backlog recipe:
- `pro-backlog-recipe.md` (for Pro projects)
- `mvp-backlog-recipe.md` (for MVP projects)
- `poc-backlog-recipe.md` (for POC projects)

The backlog recipes define task schema, hierarchical numbering, dependencies, acceptance criteria, and all task-related structure.

## Unplanned Tasks

**Purpose**: Track tasks discovered during execution that weren't in the original backlog.

**Format**: Use the format defined in backlog recipes (e.g., `U-1`, `U-2`, `U-1.1` for hierarchical unplanned tasks). See backlog recipes for complete task structure.

**Guidelines**:
- Document every task discovered during execution that wasn't planned
- Save tasks here even if not urgent - can be done later
- Always notify the human when adding unplanned tasks
- Do not override this section header - add tasks below

**Reference**: For task structure and format details, see the backlog recipe (`pro-backlog-recipe.md`, `mvp-backlog-recipe.md`, or `poc-backlog-recipe.md`).

Add unplanned tasks below:

## Risks Tasks

**Purpose**: Track risks, concerns, or tasks that are potentially in scope but need attention.

**Types of risks to document**:
- Security concerns, limitations or standards to consider
- Overcomplicated code, modules, architecture
- Any enhancements that are relevant to the project
- Performance risks such as leaks or enhancements
- Complexity overkill
- When AI is not following the scope, why and what was overvibed

**Format**: Use the format `R.1`, `R.2`, etc. for risk tracking. For full task structure, see backlog recipes.

**Guidelines**:
- Document risks as they are discovered
- Do not override this section header - add risks below
- Always notify the human when adding risk tasks

Add risk tasks below:

- **R.1** (mitigated 2026-11-27): Local `AWP.md` was truncated mid-§7.5; procedures refine/test/fix/error_recovery restored from AWP recipe.
- **R.2**: Coding Phase 1 before human approves refine slice — blocked by §8.4.7 until approval.


## Procedures

1. **update**

    1.1. Review README.md and AWP.md after each step.

    1.2. Update README.md to reflect the current state

    1.3. We review AWP.md to understand next actions.

    1.4. Check for blockers, if any, we notify humans.

    1.5. Ensure docs and code are aligned, of not, notify humans.

    1.6. If you see blockers or have suggestions, document them in the Unplanned Tasks section and notify a human.

    1.7. If you see that you are not able to complete the task, notify a human.

    1.8. If at the step you were working on something new, unplanned, updating anything, or fixing a bug, remember always add it to the unplanned tasks section in AWP.md.

2. **commit**

    2.1. Commit changes using the commitStandard.

    2.2. Use the format: type(scope step): subject.

    2.3. Reference the step number in every commit message.

    2.4. Follow conventional commit standards (see commitStandard.md — aligns with [Conventional Commits](https://www.conventionalcommits.org/)).

    2.5. Include relevant files.

    2.6. **Granular commits**: Prefer atomic commits — one logical change per commit. Multiple commits on the **same** task id are encouraged (e.g. `feat` then `test`) before completing the task. Do not mix unrelated types or tasks in one commit.

    2.7. **Bug fixes** — use procedure **fix** (§10); on verified fix you MUST **commit** (see §10.4).

    2.8. **Types**: `feat`, `fix`, `docs`, `test`, `refactor`, `perf`, `chore`, `build`, `ci`, `revert` — see commitStandard.md

    2.9. **Test commits** — use procedure **test** (§9); when the test run **succeeds**, you MUST **commit** with type `test` (see §9.4). A passing test run with uncommitted test output or fixes is incomplete.

3.  **next**

    3.1. MANDATORY SEQUENCE: You MUST follow this exact sequence for "awp next":
        3.1.1. First: Execute "awp update" (read AWP.md, check status, identify blockers)
        3.1.2. Second: Execute "awp commit" (commit any pending changes)
        3.1.3. Third: Execute "awp next" (move to next actionable step)
        3.1.4. You MAY NOT skip any step in this sequence.
        3.1.5. **Live Kanban**: On update/commit/next, edit the active task `.md` — set `# Status`, append `## Activity`, move to `tasks/completed/` when done. Code commits alone do not update the board.

    3.2. If you attempt to execute "awp next" without first completing "awp update" and "awp commit", you MUST stop and ask the human for permission to skip steps.

    3.3. Identify the next actionable step and begin work.

    3.4. Check for blockers before proceeding, and confirm the additional plan with the human.

    3.5. Mark the current step 'check' [ ] as done before you start.

    3.6. **First task after init**: Prefer **`awp start`** (readiness + first task) unless the human explicitly chose `awp next` or `awp auto`. See procedure **start** (§5).

4. **check**

    4.1. Review AWP.md to determine the current actionable step.

    4.2. Find the first step not done.

    4.3. Restore context and understand what needs to be done.

    4.4. Use this when returning to work after a break or context loss.

    4.5. Ensure there are no errors or bugs in the app - you can use typecheck and linter, or any method for that matter - but always notify a human.

    4.6 If your proposition resolves the task quickly, you can set the check [ ] as done

    4.7 If the task is difficult,t add it to unplanned tasks and notify a human

    4.8 Put everything you did out of the scope to unplanned tasks and categorise it

    4.9 Put all the high-risk tasks in the High Risks section

5. **start**

    5.1. **When**: After **init**, or when the human wants to begin the **first** planned task (no completed tasks yet, or explicit restart).

    5.2. **After init — ask first**: Present the three choices and wait (see §1.14.3). Only run **start** when the human picks it or says "begin" / "start" / "first task".

    5.3. **Readiness checks** (complete before any implementation):
        5.3.1. Confirm `agentic-sdlc/` exists: backlog folder, `tasks/planned/`, `kanban/`
        5.3.2. Confirm Kanban is visible — `cd agentic-sdlc/kanban && npm run watch` if not already running
        5.3.3. Read AWP.md, README.md, and the first planned task file (lowest task id, usually `1.0`)
        5.3.4. Run **awp check** — restore context; confirm no blockers
        5.3.5. **State check**: if any task is already In Progress or in `tasks/completed/`, tell the human and suggest `awp next` or `awp auto` instead of start

    5.4. **Kickoff** (sync board before coding):
        5.4.1. `backlog_sync` with `{ "startTaskId": "<first-id>", "activity": "Project started" }`
        5.4.2. Only **one** task In Progress on Kanban

    5.5. **Begin work** on that task. When it is done, use **awp next** (update → commit → next) — not start again.

    5.6. **Report** to the human: task id started, Kanban URL, and suggest `awp next` or `awp auto` for what follows.

6. **handoff**

    6.1. Transfer task ownership between human and AI.

    6.2. Package current context and deliverables.

    6.3. Notify the receiving party with clear expectations.

    6.4. Set timeout for response and escalation rules.

7. **auto**

    7.0. **What `awp auto` is** (plain language):
        - Runs **all remaining** planned backlog tasks in order (e.g. 1.0 → 2.0 → … → 9.0)
        - Does **not** pause for the human after each task (unlike `awp next`) — unless blocked
        - **Does** pause **inside** each iteration for the full `awp next` cycle: update → implement → **commit** → next
        - It is **not** "build the whole POC, then one commit, then mark all tasks done"

    7.1. **Purpose**: Work through the entire remaining backlog by repeating the full **awp next** cycle **once per task** until none remain or a stop condition is hit. `awp auto` is a **loop of awp next** — not a single delivery sprint.

    7.2. **Scope**: `awp auto` = all tasks still in `agentic-sdlc/backlog-*/tasks/planned/` (pending or in progress), in numeric task-id order (e.g. 1.0 → 2.0 → 3.0 → …). Optional: `awp auto 2.0-5.0` limits the range.

    7.3. **STRICTLY FORBIDDEN on awp auto**:
        7.3.1. Implementing tasks 2, 3, … N before committing task 1
        7.3.2. One commit at the end covering multiple tasks or the whole POC
        7.3.3. Commit messages with a **step range** (e.g. `feat(console 1.0-9.0): deliver POC via awp auto`)
        7.3.4. Skipping `backlog_sync` between tasks (Kanban must show each card move Planned → In Progress → Completed)
        7.3.5. Treating `awp auto` as "build everything, commit once, mark all done"

    7.4. **Start once** (before the loop):
        7.4.1. If no completed tasks and nothing In Progress, run **awp start** readiness checks (§5.3) or full **awp start** kickoff for task 1
        7.4.2. Otherwise: read AWP.md, **awp check**, confirm Kanban
        7.4.3. List remaining task IDs in order; state how many iterations the loop will run

    7.5. **Per-task loop** — repeat for **each** task id until `tasks/planned/` is empty. **Finish one full cycle before starting the next task's implementation:**

        ```
        FOR each taskId in [1.0, 2.0, 3.0, …]:
          1. update    — backlog_sync { startTaskId: taskId }; review task .md
          2. implement — ONLY this task's acceptance criteria
          3. test      — awp test; on success MUST commit test(scope taskId): …
          4. commit    — ONE feat/fix commit if not yet committed: type(scope taskId): subject
          5. next      — backlog_sync { completeTaskId: taskId, startTaskId: nextId }
          6. verify    — Kanban shows this task in Completed before coding the next task
        ```

        7.5.1. **update** — `backlog_sync` with `startTaskId`; sync docs for this task only
        7.5.2. **Implement** — Complete **only** this task's acceptance criteria (no scope creep; log extras in Unplanned Tasks)
        7.5.3. **commit** — **Exactly one** commit referencing **only** the current task id (commitStandard). Push/commit before moving on.
        7.5.4. **next** — `backlog_sync` with `completeTaskId` (current) and `startTaskId` (next, if any); move `.md` to `tasks/completed/`; append `## Activity`
        7.5.5. You MAY NOT skip update, commit, or next inside the loop
        7.5.6. You MAY NOT start implementing the next task until the current task is committed and marked completed on Kanban
        7.5.7. **Checkpoint report** — after each task, before starting the next, report to the human:
            - Task id completed
            - Commit hash and message (single task id only)
            - Key files touched
            - Kanban: previous task → Completed; next task → In Progress
            If you cannot show this, you MUST NOT proceed to the next task.

    7.6. **Kanban**: The board updates only from task `.md` changes. Each loop iteration must move one card Planned → In Progress → Completed. If In Progress is empty while you code, you skipped a step.

    7.7. **Stop and hand off** when:
        - A step requires human approval (`requires_human`, approver gate)
        - You hit a blocker you cannot resolve
        - Build, test, or lint fails after a reasonable retry
        - You need a product/architecture decision — add to Unplanned Tasks and run **awp handoff**

    7.8. **Done**: When `tasks/planned/` is empty, report completed task ids and commit list (one per task). A final docs-only commit is optional; **do not** use it to land all application code.

8. **refine**

    8.1. **When**: After **init**, especially when `user.md` exists and is comprehensive; before **awp start** or **awp auto**; when a parent task (e.g. `1.0`) is too large for one commit cycle.

    8.2. **Purpose**: Turn agreed scope (`base.md`) + detailed user input (`user.md`) into **small, executable** planned tasks with clear acceptance criteria — without scope creep. For Lemo, Speckit feature tasks are also in-scope refine inputs (Speckit defines; AWP ships).

    8.3. **Read first** (in order):
        8.3.1. `user.md` — raw user brief (source material)
        8.3.2. `base.md` — agreed contract (scope boundary) — prefer `assistant/base.md`
        8.3.3. `requirements.md`, `backlog.md`, `tech-specs.md`
        8.3.4. Matching Speckit feature under `assistant/specs/` when present
        8.3.5. Next parent task in `tasks/planned/` (lowest id without completed children)

    8.4. **Refine procedure**:
        8.4.1. Identify the **next parent** task id — only refine **one parent per refine cycle** unless the human asks for more
        8.4.2. Extract from `user.md` / Speckit only items that belong to this phase and are **in scope** per `base.md`
        8.4.3. If the parent has **no** child tasks and detail is rich → create subtasks (max ~8 per parent)
        8.4.4. If subtasks already exist → review/update descriptions and acceptance criteria; do not duplicate work
        8.4.5. Work **not** in `base.md` scope → `tasks/unplanned/task-U-*.md`, not planned/
        8.4.6. **Present the slice to the human** — list task ids, titles, acceptance criteria; ask for approval
        8.4.7. You MAY NOT run **awp start** or write application code until the human approves the slice (or explicitly skips refine)

    8.5. **Sizing rules**:
        - One Kanban card ≈ one `awp next` cycle ≈ one commit
        - Break down when: > 8 hours, multiple components, vague criteria, or > 200 words in description
        - Each subtask must be independently testable

    8.6. **After approval**:
        8.6.1. Save task `.md` files; run `backlog_sync` (or `cd agentic-sdlc/kanban && npm run sync`) so Kanban updates
        8.6.2. Suggest **`awp start`** on the first executable task (`2.1` after Phase 0)

9. **test**

    9.1. **When**: After implementation on the active task; before **awp next**; when the human says `awp test`.

    9.2. Identify the **active task id** (In Progress on Kanban).

    9.3. Run project-appropriate tests / verification.

    9.4. **On success — MUST commit** with `test(scope taskId): subject`. Do not call **awp next** from test alone.

    9.5. **On failure**: Do not commit failing code; report; **awp fix** or **awp handoff**.

10. **fix**

    10.1. Fix in-scope failures for the active task; commit `fix(scope taskId): …` when verified.

    10.2. Out of scope → ask human → unplanned `U-n`.

11. **error_recovery**

    11.1. Stop; acknowledge violation; ask permission to correct; follow AWP going forward.

## Commit Standard

@see commitStandard.md

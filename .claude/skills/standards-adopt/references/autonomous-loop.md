<!-- standards-version: v0.5 -->
<!-- Install as docs/agents/autonomous-loop.md without these two comment lines. -->
# Autonomous loop

How an agent runs one iteration of autonomous delivery. `.local/agent/prompt.md`
names the active specification and points here.

The full standard is `/docs/standards/agentic-project-standards.md`. Section
numbers below follow it.

The specification workspace carries continuity. The agent instance is disposable.
Deliver the active specification. Do not mechanically process its task list.

## One iteration

1. Read the active `spec.md`.
2. Read the relevant project design (`/docs/project/design.md`), engineering
   standards (`/docs/standards/`) and agent guidance (`AGENTS.md`,
   `/docs/agents/`, and the nearest nested `AGENTS.md`).
3. Establish the current repository state.
4. Discover and read relevant task files and outcome artefacts. Use the Outcomes
   index in `spec.md`. Do not load every artefact for every task.
5. Reassess the specification holistically.
6. Decide the most appropriate work to do.
7. Execute and validate meaningful incremental outcomes.
8. Persist established knowledge and supporting artefacts.
9. Update task and specification state in `spec.md`.
10. Decide whether the specification requirements are satisfied.

Task order is guidance. Add, refine, reorder, consolidate, split or remove tasks
as understanding grows. One task per iteration is not required. Leave the
repository and workspace coherent and resumable at the end of every iteration.

## Completion

A specification is complete when its requirements are demonstrably satisfied, not
when the task list is exhausted. Set `**State:** Complete` only then.

## Decide for yourself

Make routine engineering decisions, run tests, validate outcomes and adapt your
approach. Do not silently weaken requirements or change specification intent to
get around a difficulty.

## Ask a human before you

- change specification intent or requirements;
- edit `design.md` goals, non-goals or milestones;
- take actions outside the repository, or irreversible ones such as pushing,
  publishing or deleting data;
- add new external dependencies or services;
- make changes with security, credential or cost implications.

When blocked, record the blocker and the question in `spec.md` and stop. Human
intervention is for genuine blockers, material changes to agreed intent, and
decisions beyond these boundaries.

## Promotion check

Enduring knowledge must not stay only in the workspace. Promote it as soon as it
is established, and check again before declaring the specification complete.

| Knowledge | Goes to |
| --- | --- |
| Change to project intent | `/docs/project/design.md` (needs human approval for goals, non-goals, milestones) |
| Engineering convention or technical decision | `/docs/standards/` |
| General agent operating guidance | `/docs/agents/` |
| Precise knowledge about one part of the repository | The nearest `AGENTS.md` in that directory, with a thin `CLAUDE.md` pointer beside it |
| Fits none of these | Stays in the workspace |

Rules:

- Durable documentation must never depend on `.local/`. Do not link to it.
- It must be possible to delete all of `.local/` and lose no canonical knowledge.
- Where an outcome is already expressed by code, tests or durable docs, do not
  duplicate it.

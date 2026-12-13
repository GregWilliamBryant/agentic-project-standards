<!-- standards-version: v0.6 -->
# Writing tasks

Tasks live in `spec.md` under `## Tasks`. The spec is the canonical source of
task state.

## Each task has

- A stable, specification-scoped identifier: `T1`, `T2`... Identity only. It
  implies no priority, order or dependency.
- A concise, outcome-oriented statement of a meaningful incremental outcome.
- A lifecycle state, written as a marker: `[ ]` todo, `[P]` in progress, `[C]` code
  complete, `[X]` done (section 8 of the standard). A task you draft is always `[ ]`.
  Never mark a task `[P]`, `[C]` or `[X]` when creating a spec.
- Optionally a link to a supporting task file in `tasks/`.

## Rules

- Describe an outcome, not an open-ended activity.
- Where analytical work is needed, the task must establish knowledge, resolve
  uncertainty or produce an actionable outcome that advances delivery.
- Do not create a task file for every task. Add one only where extra detail
  materially improves delivery or session continuity.
- Do not add ordering, dependencies, estimates or assignees.
- Agents may later add, split, merge, reorder or remove tasks. Do not treat the
  first list as fixed.

## Prefer / avoid

Prefer:

- Establish platform-specific installation constraints.
- Establish a reproducible performance baseline.
- Determine an appropriate filesystem change model.

Avoid:

- Investigate operating systems.
- Research performance.
- Explore filesystem options.

## Rewriting a vague task

Ask what would exist, or what would be known, when the task is done. Put that in
the sentence: "Research caching" becomes "Determine which responses are safe to
cache and for how long."

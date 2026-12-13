<!-- standards-version: v0.6 -->
# spec.md template

Replace the bracketed parts. Keep the headings and their order.

```markdown
# Specification — [Name]

**State:** Todo

**Milestone:** [Milestone name](/docs/project/design.md#roadmap)

## Intent

A concise statement describing the intended change
and why it matters.

## Requirements

- The system shall...
- When..., the system shall...
- If..., then the system shall...

## Tasks

- [ ] T1 — Intended incremental outcome.
- [ ] T2 — Intended incremental outcome.

## Outcomes

No outcome artefacts have been established.
```

Notes:

- `State` is `Todo`, `In progress` or `Complete`.
- Link to the Roadmap section and identify the milestone by **name**, not by
  number or state, so the link survives reordering. If a milestone is renamed,
  update the specs that cite it.
- Task markers are `[ ]` todo, `[P]` in progress, `[C]` code complete and `[X]` done.
  New specs use `[ ]` only.
- A task that has a supporting file links it:
  `- [ ] T3 — [Outcome](./tasks/task-name.md).`
- An outcome entry links the artefact and says why it matters:
  `- [Name](./outcomes/file.md) — what knowledge it holds.`

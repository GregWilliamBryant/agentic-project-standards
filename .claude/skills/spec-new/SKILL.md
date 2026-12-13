---
name: spec-new
description: Create a new specification workspace at .local/specs/<name>/ under the agentic project standards. Writes spec.md (intent, EARS requirements, tasks, outcomes index, milestone link) plus only the supporting files that have content. Use when the user wants to start, draft, scope or plan a new spec, feature or change for autonomous delivery. Does not make the spec active; use spec-set for that.
---

# spec-new

Create `.local/specs/<name>/spec.md` and any supporting files. Do not edit
`prompt.md`, and do not edit `design.md`.

## Procedure

1. **Check the repository.** Find the repo root. Require `docs/project/design.md`.
   If it is missing, stop and tell the user to run `standards-adopt` first. A
   spec must link to a milestone, so there is nothing to link to without it.
2. **Gather the inputs.** Ask only for what is missing:
   - **Name:** kebab-case, unique under `.local/specs/`. Never overwrite an
     existing workspace; if the name exists, say so and stop.
   - **Intent:** the intended change and why it matters, in a few sentences.
   - **Milestone:** read the Roadmap in `design.md` and pick the milestone by
     **name**. If none fits, tell the user. Adding or editing milestones needs
     human approval, so do not do it here.
   - **Guardrails:** ask whether the change may add dependencies or services,
     touch security or credentials, or incur cost. Record each answer as a
     requirement, either explicitly or as criteria. If the user has no answer,
     the default stands: the agent adds no dependency or service, spends no
     more and relaxes no guardrail. Trivial, well-established dependencies need
     no entry.
3. **Draft the requirements** using [references/ears.md](references/ears.md).
4. **Draft the tasks** using [references/tasks.md](references/tasks.md).
5. **Write `spec.md`** from [references/spec-template.md](references/spec-template.md).
   State is `Todo`. The Outcomes section starts empty or says none have been
   established.
6. **Create supporting files only when they carry content.** A task file under
   `tasks/` only where detail materially helps. An outcome under `outcomes/` only
   where knowledge already exists (for example the user supplied research), and
   add it to the Outcomes index. Never create empty directories.
7. **Check `.local/` is ignored by version control** (`git check-ignore .local`
   or `.gitignore`). If not, add `.local/` to `.gitignore` and say so.
8. **Report** the path, the milestone linked, and the requirement and task
   counts. Suggest `spec-set` to make it the active spec.

## Rules

- Do not copy project goals, non-goals or guiding principles into the spec.
- Do not add acceptance criteria. Requirements are the completion conditions.
- Do not add dependencies, estimates or assignments to tasks.
- Do not invent requirements the user has not implied. Mark guesses as
  questions in your reply, not in the file.
- The workspace must let an agent resume with no access to this conversation, so
  put everything needed in `spec.md`.

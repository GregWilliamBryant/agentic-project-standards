---
name: spec-set
description: Make a specification the active one for autonomous execution by creating or updating .local/agent/prompt.md so it names that spec. External tooling invokes prompt.md each loop iteration. Use when the user wants to start, switch or resume autonomous delivery of a spec, or says activate, set, load or run a spec. Does not create specs (use spec-new) and does not edit them.
---

# spec-set

Write `.local/agent/prompt.md` so it points at one specification. Nothing else
changes.

This is **activation**. It is not the same as the standards' "knowledge
promotion" (moving enduring knowledge into durable docs). That happens inside
the loop, at the end of the prompt.

## Procedure

1. **Find the repo root.** Require `.local/specs/`.
2. **Choose the spec.**
   - If the user named one, resolve it under `.local/specs/<name>/`.
   - Otherwise list specs whose `**State:**` is not `Complete`, with their
     states, and ask which one. Do not guess when several exist.
3. **Validate the spec.** `spec.md` must exist and contain `State`, `Milestone`,
   `Intent`, `Requirements`, `Tasks` and `Outcomes`. If it is incomplete, stop and
   say what is missing (suggest `spec-new` or fixing it). If its state is
   `Complete`, warn and ask before continuing.
4. **Check the loop guidance exists.** `docs/agents/autonomous-loop.md` must
   exist because the prompt points at it. If it is missing, stop and tell the
   user to run `standards-adopt`. Do not inline its content into the prompt: the
   standard says the prompt does not restate the standards.
5. **Report the current state.** If `.local/agent/prompt.md` exists, read it and
   name the spec it currently points at. If that spec is not `Complete`, tell the
   user it is being replaced.
6. **Write the prompt.** Create `.local/agent/` if needed. Fill
   [references/prompt-template.md](references/prompt-template.md) with the spec
   path and write it to `.local/agent/prompt.md`, replacing any existing file.
7. **Check `.local/` is ignored** by version control, as in `spec-new`. If not,
   add it to `.gitignore` and say so.
8. **Report** the active spec and the prompt path. State how the external tooling
   should invoke it only if the user asked; do not assume a tool.

## Rules

- One specification is active at a time.
- Never edit `spec.md`, `design.md` or any durable file here.
- The prompt must stay thin: spec path, a pointer to the loop guidance, and the
  final promotion step. No requirements, no copied standards.
- The prompt is disposable local state. Never reference it from durable docs.

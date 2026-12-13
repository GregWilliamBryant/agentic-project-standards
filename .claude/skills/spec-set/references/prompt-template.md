<!-- standards-version: v0.7 -->
# prompt.md template

Write this to `.local/agent/prompt.md`, replacing `<name>` with the specification
directory name. Keep it exactly this thin. Do not add requirements, tasks or
copied standards.

```markdown
# Autonomous iteration

Active specification: [.local/specs/<name>/spec.md](../specs/<name>/spec.md)

You are one iteration of an autonomous loop. Deliver the active specification.
Follow `/docs/agents/autonomous-loop.md` for how to run an iteration, and read the
repository's `AGENTS.md` first.

Final step of every iteration: promote any enduring knowledge as described under
"Knowledge and outcomes" in `/docs/agents/autonomous-loop.md`, then record whether
the specification's requirements are now satisfied.
```

Notes:

- The relative link works from `.local/agent/`. The loop guidance path is
  repository-root absolute, like other durable-doc references.
- Tool-neutral on purpose. Do not name a particular agent product or skill.
- If the user's tooling wants a different entry text, change only the
  wrapper words. The spec path, the guidance pointer and the final promotion step
  are what the standard requires.

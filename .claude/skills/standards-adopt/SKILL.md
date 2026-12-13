---
name: standards-adopt
description: Bring a repository into line with the agentic project standards (docs/project/design.md, AGENTS.md with CLAUDE.md pointers, docs/standards and docs/agents, .local/specs and .local/agent/prompt.md). Scaffolds an empty repo, or audits an existing one and strongly pushes a restructure, finding old docs, rules, agent files, roadmaps and TODOs that need to be moved, merged or rewired. Use when setting up, adopting, migrating, auditing or checking a repo against the standards.
---

# standards-adopt

One skill for setup and migration. The repository's state picks the path.

Run the bundled script from the target repo root (or pass the path). It is
read-only:

```
python3 <skill-dir>/scripts/audit.py . --inventory
python3 <skill-dir>/scripts/audit.py . --check
```

## 1. Detect

Run `--inventory`. The last line says whether the repo is greenfield.

- **Greenfield** (no instruction files, no `docs/`): go to step 2.
- **Existing**: go to step 3.

If the user only wants to know where a repo stands, run `--check`, report the
result, and stop.

## 2. Greenfield: scaffold

Follow [references/scaffold.md](references/scaffold.md):

1. Root `AGENTS.md` and a thin `CLAUDE.md` pointer.
2. `docs/project/design.md` with all six sections. Ask the user for the Context,
   Goals, Non-goals, Guiding principles, Success statement and first milestones.
   Do not invent them. If they are not ready, write the headings with a
   `To be confirmed` line and say so.
3. `docs/standards/` and `docs/agents/`, only with content they hold.
4. `docs/standards/agentic-project-standards.md`, a verbatim copy of
   [assets/agentic-project-standards.md](assets/agentic-project-standards.md).
5. `docs/agents/autonomous-loop.md` from
   [references/autonomous-loop.md](references/autonomous-loop.md).
6. `.local/` in `.gitignore`.

Go to step 7.

## 3. Existing: classify

Read every file the inventory lists, and the files it flags as competing
structures. Classify each part using
[references/classification.md](references/classification.md): a destination and
an action (move, merge, rewrite, delete, keep).

**Push the restructure.** The default is to move. Treat "keep" as needing a
reason, and challenge it. The main targets are rules and guidance scattered
across tool-specific files (`CLAUDE.md`, `.cursorrules`, `.claude/rules`,
`.github/copilot-instructions.md`, agent definitions), plans and roadmaps outside
`design.md`, and local state in a layout the standard does not define. Each fact
gets one home.

## 4. Present the plan, then wait

Show one table:

| File or part | Finding | Destination | Action | Reason (for keep) |

Then list:

- links and references that need rewiring (grep for each old path);
- files to be deleted, and what absorbs their content;
- drafts for `design.md` goals, non-goals and milestones, marked as proposals;
- tool files that stay, and what they will point at.

**Do not move, rewrite or delete anything before the user approves the plan.**
Take edits to the plan, then apply.

## 5. Apply

- Use `git mv` where the repo is a git repo, so history follows.
- Move content, then rewrite the old file to a pointer or remove it, as planned.
- Rewire every inbound reference you recorded. No dangling links.
- Install `docs/standards/agentic-project-standards.md` as a verbatim copy of
  the bundled asset. If one already exists and differs, show the difference and
  replace it only with approval. Do not hand-edit the installed copy.
- Install `docs/agents/autonomous-loop.md`. Link both from root `AGENTS.md`.
- Ensure `.local/` is ignored.
- Convert in-flight plans and TODOs into specs by following the `spec-new` skill's
  procedure. Do not create `.local/` content by hand.
- Never edit goals, non-goals or milestones beyond what the user approved.
- Do not commit or push unless asked.

## 7. Verify

Run `--check`. Fix every FAIL. Explain each WARN or leave it with a recorded
reason. Then work through the manual checks in
[references/conformance.md](references/conformance.md).

## 8. Report

State what moved, merged and was deleted; what stayed and why; links rewired;
remaining failures; and next steps (usually `spec-new`, then `spec-set`).

## Rules

- Follow the standard as written. Do not introduce documentation structures or
  process ceremony without establishing their value.
- Durable docs never depend on `.local/`.
- Anything irreversible or outside the repository needs user approval.

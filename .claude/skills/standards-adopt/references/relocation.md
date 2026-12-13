<!-- standards-version: v0.5 -->
# Discussing and relocating

Relocation is a conversation first and a file operation second. Nothing moves
until the user has agreed to that move.

## Group the changes

From the audit's destination table, sort the changes into three kinds.

| Kind | Examples | How to handle |
| --- | --- | --- |
| **Major changes** | Folding one document into another, splitting a long file, retiring a whole directory, merging duplicate agent definitions, changing where rules live | Discuss each one separately and wait for a decision |
| **Routine moves** | Moving a file to the directory the standard names, turning `CLAUDE.md` into a pointer | Present together as one batch for a single approval |
| **Leave alone** | Files that stay where they are, with a reason | List them so the user can challenge each |

## Discussing a major change

Present each in the same shape, plainly:

> **Fold `docs/architecture/phase-one-task-plan.md` into the specification workspace.**
> *What it is now:* a 136-line task plan, linked from nowhere.
> *Proposed:* its open tasks become tasks in the adoption spec; its design
> reasoning becomes `outcomes/phase-one-approach.md`; the original is deleted.
> *Why:* tasks belong to specs, and a plan in `docs/` is a competing structure.
> *You lose:* nothing, since every section is accounted for below.
> *Alternatives:* keep it as a historical record under `docs/standards/`, or
> delete it outright if it is finished.
> *My recommendation:* the proposal above.

Then ask one clear question and wait. Do not stack several decisions in one
question. Take the user's knowledge seriously: they may know a file is still
load-bearing, or that a rule exists because of an incident.

Push toward restructure: if the user wants to keep something in place, ask what
would break if it moved, and record their reason. Accept a real reason. Do not
accept "it's always been there".

## Splitting a file

When one file holds several destinations:

1. List its sections (heading and line range) with a destination and action for
   each, in the plan, not just one row for the whole file.
2. Content moves **verbatim** by default. Say so. Any rewording is flagged as a
   rewrite, because reworded rules can change meaning.
3. A section that fits two destinations goes in a "needs your decision" list with
   your recommended answer.
4. After applying, show an accounting: every section of the source is either
   at a named destination or deliberately dropped, with the reason.

## Folding and merging

When two files overlap:

- Name the owner: the file that will hold the fact.
- Show the overlap (the duplicated paragraphs from `--problems`).
- If they disagree, stop and ask which is right. Do not choose silently.
- Delete or reduce the non-owner to a pointer.

## Tool files

For `.cursorrules`, `.windsurfrules`, `.github/copilot-instructions.md`,
`.claude/rules`, `.claude/agents`, `.opencode/*`: the rules move to durable docs
and the tool file becomes a short pointer or keeps only what the tool needs
(path scoping, tool permissions). Where the same agent definition exists for two
tools, ask whether to keep one source and point the other at it.

## Apply

Only after the decisions for that group are recorded:

1. Use `git mv` in a git repo, so history follows. Otherwise `mv`.
2. Move content, then reduce or remove the old file as agreed.
3. Rewire every inbound reference. Grep for the old path, including docs, code
   comments, scripts, CI files and tool configs. No dangling links.
4. Do not edit `design.md` goals, non-goals or milestones except as agreed.
5. Do not commit or push unless the user asks. Offer to commit per group.
6. Re-run `--problems` and `--check`. The dangling-link count must not rise.
7. Show the accounting for any split or fold.

Do the groups one at a time (routine batch, then each major change) so the user
can stop partway with the repo coherent.

## Decision log

Keep a running table in the conversation, and in the adoption spec's outcomes if
one exists:

| # | Change | Decision | Reason | Done |
| --- | --- | --- | --- | --- |

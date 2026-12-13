<!-- standards-version: v0.5 -->
# Rebuilding specifications from existing task files

Repos often hold tasks in many places: checklists in docs, TODO files, plan files,
old loop state (for example `.local/ralph/tasks`), issue exports, milestone notes.
The standard has one home for them: specification workspaces, with tasks inside
`spec.md`. There is no independent task management structure.

This is a conversation, not a conversion. Talk the user through each step and
decide with them.

Prerequisite: `docs/project/design.md` exists with a Roadmap, because every spec
links a milestone by name. If it does not, do [design-bootstrap.md](design-bootstrap.md)
first.

For writing the specs, use the `spec-new` skill's procedure and references: EARS in
`../spec-new/references/ears.md`, task rules in `../spec-new/references/tasks.md`,
the template in `../spec-new/references/spec-template.md`. If `spec-new` is not
installed, read the same three rules from the standard
(`/docs/standards/agentic-project-standards.md`, sections 5, 6 and 8).

## 1. Find every source

Run `audit.py . --tasks`. Add anything the user mentions that the script cannot
see (issue trackers, chat notes, a wiki). For each source, read it and record:

- what it tracks and for which area of the project;
- open vs done counts, and the age of the last change;
- whether it is live, finished, abandoned or a snapshot (verification `before/`
  copies and iteration snapshots are history, not live work);
- whether it carries requirements, design reasoning or progress notes mixed in
  with tasks.

Tell the user what you found as a short table before going further.

## 2. Separate live from history

- **Live**: open work someone still intends to do. Becomes tasks.
- **Finished**: completed lists. Do not carry over every done item. Keep only what
  is still useful as knowledge (an outcome), then retire the file.
- **Abandoned**: ask. Drop it, or record the decision and reason.
- **Snapshots and logs**: history. Retire, or leave under a clearly named
  historical location if the user wants it kept. They never become tasks.

A long list of completed tasks does not become one task per item. It becomes, at
most, an outcome describing what exists now.

## 3. Cluster into specifications

Propose how the live material groups into specs. Each spec is one self-contained
unit of delivery, answering one change. Group by intent, not by file:

- tasks from different files about one change belong to one spec;
- one big file about several changes becomes several specs;
- unrelated chores are not one "misc" spec; ask whether they matter.

Present the proposal as a table: proposed spec name, intent in a sentence, source
files and sections, milestone it contributes to, rough task count. Keep it small:
prefer few specs the user will actually deliver over many speculative ones.

Discuss and adjust. Ask which spec is the priority, which milestone each serves,
and whether any milestone is missing (adding one needs the user's approval and is
done in `design.md`).

## 4. Rebuild each spec

For each agreed spec, draft with the user:

1. **Intent**: a few sentences on the change and why it matters, in the user's
   words where they gave them.
2. **Requirements**: derived from what the old tasks and docs imply the system must
   do, rewritten in EARS. Old checklists describe activity; requirements describe
   what must be true. Say which requirements you inferred, and ask the user to
   confirm them. Do not invent requirements.
3. **Tasks**: rewritten as outcome-oriented, specification-scoped IDs `T1...`.
   Merge duplicates, split open-ended items, and drop dependencies and ordering.
   Keep task files only where detail materially helps.
4. **Outcomes**: design reasoning, decisions and measurements worth keeping become
   outcome artefacts, listed in the Outcomes index. Do not copy chronological logs.

Create each workspace with the `spec-new` procedure. Do not create `.local/`
content by hand outside it, and do not write `prompt.md` here; `spec-set` does
that when the user chooses what to run.

## 5. Retire the old sources

For each source, with the user's agreement:

1. Confirm every live item landed in a spec and every useful reasoning landed in
   an outcome (show the accounting: source section to destination).
2. Remove the file, or reduce it to a pointer if other things link to it.
3. Rewire references. No dangling links.
4. If it was tool state (a loop runner reading `.local/ralph/*`), tell the user
   what reads it and what will break. Do not delete state a running tool depends
   on without their say.

## 6. Walk through the process

Finish by explaining the new flow in a few lines, tailored to the repo: specs live
in `.local/specs/`, `spec-set` makes one active, the loop reads
`.local/agent/prompt.md`, tasks are updated in `spec.md`, enduring knowledge is
promoted to durable docs. Show the first spec and ask if it reads as they
expect.

## Cautions

- `.local/` is excluded from version control. New specs exist only on this
  machine. Tell the user; if tasks matter to others, say that durable knowledge
  belongs in `docs/` and the milestone in `design.md`.
- Do not mark anything complete that you have not verified.
- If a source is large (hundreds of items), sample and summarise with the user
  instead of rewriting every line.

<!-- standards-version: v0.7 -->
# Full audit

A read-only pass over everything that carries instructions, plans or project
knowledge. It ends with a report you discuss with the user before anything moves.
Do not change any file during the audit.

## Run the passes

From the repo root:

```
python3 <skill-dir>/scripts/audit.py . --inventory   # what exists
python3 <skill-dir>/scripts/audit.py . --problems    # mechanical problem spots
python3 <skill-dir>/scripts/audit.py . --tasks       # where tasks and plans live
python3 <skill-dir>/scripts/audit.py . --check       # conformance baseline (S1-S16)
```

The scripts find candidates. They do not judge. You read the files.

## Read, don't skim

For every file in the inventory, and every file the task pass flags:

- Read it fully, or for very long files read the headings and sample each
  section. Say which you did.
- Write down what it is *for*: who reads it and when.
- Split it into parts by topic (see [classification.md](classification.md)).
- Note what it links to and what links to it.
- Judge whether it is current. Check a few concrete claims against the code
  (paths, commands, names). Say which claims you checked.

Repos with many files: group by directory, read the largest and the most
referenced first, and tell the user what you sampled and what you did not read.

## Problem spots to look for

The `--problems` pass finds the first five. The rest need reading.

| Problem | Why it matters |
| --- | --- |
| Dangling links | Agents and people follow them into nothing |
| Duplicated text across files | Two homes for one fact will drift; one is wrong already |
| Oversized docs (over about 400 lines) | Too long to load; usually several topics in one file |
| Orphaned docs | Nothing links to them, so nobody reads them; either stale or undiscoverable |
| Double entry points | Rules split across `CLAUDE.md`, `AGENTS.md` and tool files; tools see different rules |
| Tool-specific rules (`.cursorrules`, `.windsurfrules`, copilot instructions) | Rules locked to one tool |
| Duplicated agent definitions across tools (for example `.claude/agents` and `.opencode/agents`) | Same prompt maintained twice |
| Plans, roadmaps, TODOs outside `design.md` and `.local/specs/` | Competing structures |
| Local state in a layout the standard does not define (for example `.local/ralph`) | Competing execution state; see [task-consolidation.md](task-consolidation.md) |
| Contradictions between documents | Agents cannot tell which to believe |
| Claims that no longer match the code | Misleads every reader |
| Rules with no owner or reason | Hard to keep or retire |
| Durable docs that depend on `.local/` | Breaks if `.local/` is deleted |
| Secrets, tokens, credentials in docs | Stop and tell the user; do not copy them anywhere |
| Generated files or historical records mixed in with live docs | Obscures what is current |

Rank findings **High** (misleads agents or breaks things now), **Medium**
(causes drift), **Low** (tidiness).

## Categorise

Assign every part of every file a destination category, using
[classification.md](classification.md): `design.md`, `docs/standards/`,
`docs/agents/`, nested `AGENTS.md`, root `AGENTS.md`, `.local/specs/`, keep for
humans, tool config, merge, delete.

## The audit report

Present it in the conversation, in this order, and keep each section short. Offer
to save it (see "Keeping it" below).

1. **Summary**: counts of files read, parts classified, problems by severity, and
   a one-sentence verdict (for example "scattered rules, no design doc, two
   competing task systems").
2. **Where things are now vs where they should sit**: a table of file, what it
   holds, destination, proposed action. Group by destination.
3. **Problem spots**: ranked list, each with file, what is wrong, why it
   matters, and a suggested fix.
4. **Major changes**: the handful of moves, folds and splits that reshape the
   repo (for example "fold `.claude/rules/typescript.md` into
   `docs/standards/`"). These get discussed one at a time; see
   [relocation.md](relocation.md).
5. **What I did not read or check**, and anything I could not judge.
6. **Suggested order**: usually design file, then relocation, then tasks.

Then stop and talk it through. Ask what the user disagrees with, what they know
that the files do not say, and which areas to leave alone.

## Keeping it

An audit of a large repo outlives one session. Once `design.md` exists (so a spec
can link a milestone), offer to save the report and the agreed plan as outcomes in
an adoption spec, `.local/specs/adopt-standards/`, created with the `spec-new`
procedure. That makes the migration resumable by any agent. If the user declines,
keep a running decision log in the conversation instead.

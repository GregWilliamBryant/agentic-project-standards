---
name: standards-adopt
description: Adopt the agentic project standards in a repository through a full, conversational audit and restructure. Audits every existing doc, rule, agent file, roadmap and task list; categorises where each belongs and relocates it; discusses major moves and folds with the user; highlights problem spots; helps establish docs/project/design.md; rebuilds specifications from scattered task files; installs the standards, the loop guidance and the AGENTS.md/CLAUDE.md pointers. Also scaffolds an empty repo. Use when setting up, adopting, migrating, auditing or checking a repo against the standards.
---

# standards-adopt

A full audit and guided restructure. It is a conversation: audit, discuss, then
change. A big repo takes several sessions, so each phase ends at a stable point you
can stop at.

Scripts (read-only), run from the repo root:

```
python3 <skill-dir>/scripts/audit.py . --inventory   # what exists
python3 <skill-dir>/scripts/audit.py . --problems    # dangling links, duplicates, orphans...
python3 <skill-dir>/scripts/audit.py . --tasks       # where tasks and plans live
python3 <skill-dir>/scripts/audit.py . --check       # conformance (S1-S16)
```

## Ground rules

- **Audit before acting, discuss before changing.** Nothing moves, merges, is
  rewritten or deleted until the user has agreed to that change.
- **Push toward restructure.** The default is to move things to where the standard
  puts them. "Keep" needs a reason, and you challenge weak ones.
- **Major changes are discussed one at a time**; routine moves are batched.
- **The user owns the project's intent.** Goals, non-goals and milestones are
  drafts they confirm. Do not invent them.
- Follow the standard as written. Do not add structures or ceremony it does not
  define. Durable docs never depend on `.local/`.
- Never commit or push unless asked. Anything irreversible or outside the repo
  needs approval.
- Keep a decision log in the conversation (see
  [references/relocation.md](references/relocation.md)).

## Phases

Each phase has a reference file with the detail. Read it when you start the phase.

### 0. Orient

Run `--inventory`. Its last line says whether the repo is greenfield. Ask what the
user wants: a full adoption, or only to see where the repo stands (then run the
audit, report, and stop). For a greenfield repo skip to phase 2 and then phase 5.

### 1. Audit

Follow [references/audit.md](references/audit.md). Run all four passes, read the
files, categorise every part by destination
([references/classification.md](references/classification.md)), and present the
audit report: summary, where things are versus where they should sit, ranked
problem spots, the major changes, what you did not check, and a suggested order.
Then stop and discuss. Ask what to leave alone and what the user knows that the
files do not say.

### 2. Design file

Follow [references/design-bootstrap.md](references/design-bootstrap.md). Mine the
existing material, interview the user section by section, draft the milestones from
old roadmaps, and iterate until they approve. Write `docs/project/design.md` only
then. Skeleton: [references/scaffold.md](references/scaffold.md).

### 3. Relocate

Follow [references/relocation.md](references/relocation.md). Sort the changes into
major, routine and leave-alone. Discuss each major change with the user and record
the decision. Then apply group by group: `git mv`, move content verbatim,
reduce or remove old files, rewire every inbound reference, and show an accounting
for every split or fold. Re-run `--problems` after each group.

### 4. Tasks into specs

Follow [references/task-consolidation.md](references/task-consolidation.md). Find
every task and plan source, separate live from history, propose how the live work
clusters into specifications, rebuild each with the user (intent, EARS
requirements, outcome-oriented tasks, outcomes), create them with the `spec-new`
procedure, retire the old sources, and walk the user through the new flow. Do not
write `prompt.md`; that is `spec-set`.

### 5. Install and verify

- Install `docs/standards/agentic-project-standards.md` as a verbatim copy of
  [assets/agentic-project-standards.md](assets/agentic-project-standards.md). If
  one exists and differs, show the difference and replace it only with approval.
  Do not hand-edit it.
- Install `docs/agents/autonomous-loop.md` from
  [references/autonomous-loop.md](references/autonomous-loop.md) (without the
  leading comment lines).
- Make the root `AGENTS.md` a concise index linking onward, and each `CLAUDE.md`
  a thin pointer ([references/scaffold.md](references/scaffold.md)).
- Ensure `.local/` is in `.gitignore`.
- Run `--check` and fix every FAIL. Explain each WARN or record a reason. Then work
  through the manual checks in
  [references/conformance.md](references/conformance.md).

### 6. Report

State what moved, merged, split and was deleted; what stayed and why; links
rewired; specs created; failures that remain; and what to do next (choose a spec
and run `spec-set`). Offer to commit, group by group.

## Greenfield

With nothing to audit, run phase 2 (design file, with the user), then phase 5. The
scaffold in [references/scaffold.md](references/scaffold.md) shows the target.
Create `.local/` content only through `spec-new` and `spec-set`.

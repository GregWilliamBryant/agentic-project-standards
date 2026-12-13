---
name: standards-adopt
description: Adopt or renew agentic project standards in a repository. Determines whether to scaffold a greenfield repo, migrate an existing repo, reconcile a previous adoption against the bundled canonical standards, or check current conformance. Preserves project knowledge and execution continuity; installs and verifies standards and derived agent guidance. Use for initial adoption, repeat adoption, upgrades, migration and conformance audits.
---

# standards-adopt

Adoption is an ongoing conformance capability, not a one-off restructure.
Use the bundled canonical standards and derived guidance as the target. Match the
scope of audit and reconciliation to the repository's current state.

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

Run `--inventory` and inspect the installed standards, design and loop guidance.
WHEN the user requests an audit only, report findings without changing files.
Otherwise determine the appropriate approach from the evidence:

| Repository state | Approach |
| --- | --- |
| Greenfield | Establish design and scaffold (phases 2 and 5). |
| Existing, unadopted | Audit and migrate existing knowledge (phases 1–5). |
| Previously adopted, outdated | Follow [references/reconcile.md](references/reconcile.md). |
| Previously adopted, current | Follow the same reconciliation procedure; check for drift and change only what is needed. |

Treat partial adoption according to the structures and knowledge actually present.
Do not recreate an established design or repeat a full migration merely because
the installed standards are missing or outdated. Expand the audit only where
evidence warrants it.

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
- Install or refresh `docs/agents/autonomous-loop.md` from
  [references/autonomous-loop.md](references/autonomous-loop.md) (without the
  leading comment lines). Compare before replacing; preserve any unique local
  knowledge in the appropriate durable location with approval.
- Make the root `AGENTS.md` a concise index linking onward, and each `CLAUDE.md`
  a thin pointer ([references/scaffold.md](references/scaffold.md)).
- Ensure `.local/` is in `.gitignore`.
- Run `--check` and fix every FAIL. Explain each WARN or record a reason. Then work
  through the manual checks in
  [references/conformance.md](references/conformance.md).

### 6. Report

State the adoption approach, previous and target standards versions, changes
made, knowledge preserved, any unresolved differences and conformance results.
For initial adoption, also report moves, merges, deletions and specs created.
For repeat adoption, report whether the active specification was preserved and
whether no changes were needed. Offer to commit only when changes exist.

## Greenfield

With nothing to audit, run phase 2 (design file, with the user), then phase 5. The
scaffold in [references/scaffold.md](references/scaffold.md) shows the target.
Create `.local/` content only through `spec-new` and `spec-set`.

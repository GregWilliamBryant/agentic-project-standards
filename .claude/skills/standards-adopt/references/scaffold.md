<!-- standards-version: v0.5 -->
# Target structure and scaffolding

The paths are established conventions, not alternatives. Do not introduce
competing structures for specifications, plans, research, results or execution
state.

```
/
├── AGENTS.md
├── CLAUDE.md
├── docs/
│   ├── agents/
│   │   └── autonomous-loop.md
│   ├── standards/
│   │   └── agentic-project-standards.md
│   └── project/
│       └── design.md
└── .local/                 # entirely excluded from version control
    ├── agent/
    │   └── prompt.md       # created by spec-set
    └── specs/
        └── [name]/spec.md  # created by spec-new
```

Create `.local/` content only through `spec-new` and `spec-set`. Create only
directories that will hold something.

## Roles

| Path | Role |
| --- | --- |
| `AGENTS.md` (root) | Concise, tool-neutral entry point. Links onward rather than restating. |
| `CLAUDE.md` (root) | Thin pointer to `AGENTS.md`. No unique content. |
| `AGENTS.md` / `CLAUDE.md` (nested) | Localised guidance for the directory they sit in. Content in `AGENTS.md`, pointer in `CLAUDE.md`. |
| `/docs/agents/` | Longer agent-specific guidance, referenced from `AGENTS.md`. |
| `/docs/standards/` | Engineering standards, for humans and agents. |
| `/docs/project/design.md` | Project design. |

Localised guidance is durable and version-controlled, holds precise knowledge
about that directory in preference to general rules, and never depends on
`.local/`.

## `CLAUDE.md` pointer

```markdown
See [AGENTS.md](./AGENTS.md).
```

(In a nested directory the same line, relative to that directory.)

## Root `AGENTS.md` skeleton

Keep it short. Link, do not restate.

```markdown
# [Project] — agent guide

- Project intent and roadmap: [docs/project/design.md](docs/project/design.md)
- Engineering standards: [docs/standards/](docs/standards/)
- Agentic project standards (full text): [docs/standards/agentic-project-standards.md](docs/standards/agentic-project-standards.md)
- Agent guidance: [docs/agents/](docs/agents/)
- Autonomous delivery: [docs/agents/autonomous-loop.md](docs/agents/autonomous-loop.md)

[Only the commands and rules an agent needs before touching anything: how to
build, test, verify, and any hard boundaries.]
```

## `docs/project/design.md` skeleton

One document. Lightweight, stakeholder-friendly. All six sections are required.

```markdown
# [Project] — design

## Context
One cohesive story: current circumstances, the problem or opportunity, the
desired future state and why the change matters.

## Goals
- Enduring outcomes the project intends to achieve.

## Non-goals
- Outcomes deliberately excluded from scope.

## Guiding principles
- Project-specific principles for decisions and trade-offs. Do not repeat
  general engineering standards.

## Success statement
A concise narrative of the long-term state when the project succeeds.

## Roadmap

### MS 1 — [Name] — Todo

One or two sentences: the intended outcome and why it matters.
```

Milestone rules: states are `Todo`, `In progress`, `Complete`. No goals,
dependencies, acceptance criteria, plans, estimates or assignees per milestone.
Order is anticipated progression, not a dependency. Numbering is positional.
Do not create separate roadmap or milestone documents.

When migrating, draft `design.md` from existing material but mark goals,
non-goals and milestones for the user to confirm. Editing them needs human
approval.

## `.gitignore`

Add `.local/`. The whole directory is excluded.

## Install the standards

Copy `assets/agentic-project-standards.md` verbatim to
`docs/standards/agentic-project-standards.md`. It is the full standard this
repository follows, so agents and humans can read it without leaving the repo.
Keep it as installed: to update it, rerun `standards-adopt` rather than editing
by hand. The asset's version is the first line stating `Status: vX.Y`.

## Install the loop guidance

Copy [autonomous-loop.md](autonomous-loop.md) to
`docs/agents/autonomous-loop.md`, without the leading HTML comments. Link it from
root `AGENTS.md`.

On repeat adoption compare both managed files against their bundled sources.
Replace only differing files after approval; preserve unique local knowledge
before replacement. See [reconcile.md](reconcile.md).

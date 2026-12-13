<!-- standards-version: v0.5 -->
# Classifying existing material

Adoption is a restructure, not a bolt-on. Every instruction-bearing file gets a
destination and an action. **The default action is to move it.** Keeping a file
where it is needs a stated reason.

## Destinations

| If the material is... | Destination |
| --- | --- |
| Why the project exists, scope, direction, principles, success | `docs/project/design.md` sections |
| Roadmap, phases, planned versions, release themes | `design.md` Roadmap as milestones (outcome only; drop plans and estimates) |
| An in-flight plan, TODO list, task list, research notes, spike results | `.local/specs/<name>/` via `spec-new` (requirements, tasks, outcomes) |
| Coding style, testing, review, architecture, conventions | `docs/standards/` |
| How agents should work here in general | `docs/agents/` |
| Facts about one directory or module | nearest `AGENTS.md`, with `CLAUDE.md` pointer |
| Short entry point for agents | root `AGENTS.md` |
| Duplicate of another file | merge into the single owner, delete the duplicate |
| Out of date, wrong or contradicted | delete (after showing the user) |
| Tool-specific config that cannot move (see below) | keep, but make it point at the durable doc |

## Known files and their usual fate

| Found | Usual action |
| --- | --- |
| Root `CLAUDE.md` with content | Move content to `AGENTS.md` or `docs/`; leave a pointer |
| Root `AGENTS.md` that is long | Split: keep an index, move detail to `docs/agents/` and `docs/standards/` |
| `.cursorrules`, `.cursor/rules/*`, `.github/copilot-instructions.md`, `GEMINI.md`, `.windsurfrules` | Move content to durable docs; reduce the file to a pointer to `AGENTS.md` if the tool needs it |
| `.claude/rules/*` | Move general rules to `docs/standards/` or `docs/agents/`; keep only rules that are tool-triggering scoping (for example path globs), pointing at the doc |
| `.claude/agents/*`, `.opencode/*`, `.agent/*` | Tool configuration. Keep in place, but strip duplicated rules and point at `AGENTS.md` and `docs/` |
| `.local/*` or other ignored state with a different layout (for example `.local/ralph`) | Map onto `.local/specs/` and `.local/agent/`, or flag for removal. Do not leave a competing structure |
| `ROADMAP.md`, `PLAN*.md`, `TODO*.md`, `docs/plans/*`, `docs/roadmap/*` | Roadmap into `design.md` milestones; plans and TODOs into specs; delete the originals once migrated |
| `docs/architecture/*`, `docs/adr/*` | Technical decisions to `docs/standards/` (or keep as durable docs, linked from the standards); no dependence on `.local/` |
| `CONTRIBUTING.md`, `README.md` | Keep for humans. Move agent-only rules out; link to `AGENTS.md`. Do not duplicate |

## Splitting

One file often holds several destinations. Classify the **parts**, not the file.
How to present a split, handle sections that fit two places, and account for every
section afterwards is in [relocation.md](relocation.md). Content moves verbatim by
default; rewording is flagged.

## Procedure for each file

1. Read it. Split it by topic into sections (heading and line range).
2. Assign each section a destination from the table.
3. Choose an action: **move**, **merge**, **rewrite** (reduce to a pointer),
   **delete**, or **keep** (with a one-line reason).
4. Note every inbound reference (grep for the old path) so links can be rewired.
5. Put sections that fit more than one destination on the "needs your decision"
   list with a recommendation.

## Pushing the restructure

- Challenge "keep". Acceptable reasons: a tool requires the file at that path;
  it is already the right durable doc in the right place. "It works as is" and
  "people know where it is" are not reasons by themselves.
- Prefer fewer, owned files over many overlapping ones. Each fact has one home.
- Rules scattered across tool-specific files are the main target. Consolidate
  them so every tool reads the same source.
- Do not introduce structures the standard does not define.
- Do not delete anything without showing the user the plan first.
- Do not change goals, non-goals or milestones silently. Present drafts as
  proposals for approval.

# Agentic Project Standards

Foundation standards for agent workflows, projects, skills and resources. Other projects reference these standards rather than restating them.

Status: v0.5 — adds the autonomous loop prompt. Open to review and refinement.

---

## 1. Repository structure

Keep shared, durable project knowledge clearly separate from transient contributor execution state.

```
/
├── AGENTS.md
├── CLAUDE.md
├── docs/
│   ├── agents/
│   ├── standards/
│   └── project/
│       └── design.md
└── .local/
    ├── agent/
    │   └── prompt.md
    └── specs/
        └── [specification-name]/
            ├── spec.md
            ├── tasks/
            │   └── [task-name].md
            └── outcomes/
                └── [outcome-artefact]
```

These paths are established conventions, not illustrative alternatives.

| Location | Holds | Lifetime |
| --- | --- | --- |
| `/docs/project/` | Canonical, version-controlled project knowledge | Survives individual contributors, agents, sessions and repository clones |
| `/.local/agent/` | Loop entry points for external tooling. Holds `prompt.md`: transient, contributor-owned, disposable | Local workspace only; excluded from version control |
| `/.local/specs/` | Canonical location for local specification workspaces: transient, contributor-owned execution state | May persist across agent sessions, but is scoped to the local workspace and excluded from version control |

- `/docs/project/design.md` is the canonical source of project intent and direction.
- `/.local/specs/` is the canonical location for local specification workspaces.
- `/.local/agent/prompt.md` is the canonical entry point for autonomous execution. See section 10.
- Each specification owns an independent directory.
- Each specification workspace must contain `spec.md`.
- Each specification may contain `tasks/` and `outcomes/` directories where required. Do not introduce empty directories unnecessarily.
- The entire `/.local/` directory must be excluded from version control.
- Tasks belong to specification workspaces. There is no independent task management structure.
- Do not introduce competing structures for specifications, plans, research, results or execution state.

Documentation roles:

| Path | Role |
| --- | --- |
| `AGENTS.md` (root) | Concise, tool-neutral entry point for agents. Links onward rather than restating. |
| `CLAUDE.md` (root) | Thin pointer to `AGENTS.md`. Carries no unique content. |
| `AGENTS.md` / `CLAUDE.md` (nested) | Localised guidance for the directory they sit in. See below. |
| `/docs/agents/` | Longer agent-specific guidance, referenced from `AGENTS.md`. |
| `/docs/standards/` | Engineering standards, for humans and agents. |
| `/docs/project/` | Project design (`design.md`). |

Localised agent guidance:

- `AGENTS.md` and `CLAUDE.md` files are generated throughout the repository, in the directory they concern, whenever localised learning is established.
- They hold precise knowledge about that part of the repository, in preference to general learning or rules, which belong in the root files, `/docs/agents/` or `/docs/standards/`.
- A nested `CLAUDE.md` is a thin pointer to the `AGENTS.md` beside it. Content lives in `AGENTS.md`.
- Localised guidance is durable and version-controlled. It must not depend on transient local execution state.

Durable does not mean immutable. Project documentation is our current shared understanding and stays open to review, challenge and refinement.

## 2. Project design

`/docs/project/design.md` is a single document and the canonical source of project intent and direction. It is lightweight, stakeholder-friendly and accessible to both humans and agents.

It must contain these sections:

- **Context** — A stakeholder-friendly narrative covering the current circumstances, the problem or opportunity, the desired future state and why the change matters. Always one cohesive story, not separate problem and opportunity statements.
- **Goals** — The enduring outcomes the project intends to achieve.
- **Non-goals** — Outcomes deliberately excluded from the project's scope.
- **Guiding principles** — Project-specific principles that inform decisions and trade-offs, without duplicating general engineering standards.
- **Success statement** — A concise narrative describing the desired long-term state when the project succeeds.
- **Roadmap** — A naturally ordered collection of lightweight milestones describing the anticipated evolution of the project. Milestones live directly within this section.

Do not introduce separate roadmap or milestone documents.

## 3. Milestones

Format:

```markdown
### MS 1 — [Name] — [State]

A concise executive statement capturing the intended
outcome and why it matters.
```

Supported states: **Todo**, **In progress**, **Complete**.

Standards:

- Express the intended outcome and its value in minimal text, preferably one or two sentences.
- Remain stakeholder-friendly and implementation-agnostic.
- Do not introduce milestone-level goals, non-goals, dependencies, acceptance criteria, implementation plans, estimates or contributor assignments.
- Ordering is the natural anticipated progression of the project, not mandatory sequencing or a formal dependency relationship.
- Contributors and agents are not required to construct or maintain mental dependency trees between milestones.
- Embrace opportunities to advance future milestones where appropriate.
- Milestones are continuously reviewable and may be refined, reordered, introduced, consolidated or removed as understanding evolves.
- Numbering is positional, not a permanent identifier.
- Completion is the realisation of the intended outcome, not the completion of individual specifications or tasks.

Milestones communicate direction, not specification.

## 4. Specification workspace

A specification workspace is the self-contained unit of autonomous delivery and persistent execution context. It lives at `/.local/specs/[specification-name]/`.

Example:

```
.local/specs/installer/
├── spec.md
├── tasks/
│   └── installer-cleanup.md
└── outcomes/
    ├── mac-vs-windows.md
    ├── filesystem-model.md
    ├── performance-baseline.csv
    └── prototype/
```

| Path | Status | Responsibility |
| --- | --- | --- |
| `spec.md` | Mandatory | The entry point and canonical source of specification intent, requirements, execution state and outcome discovery. |
| `tasks/` | Optional | Supporting execution documents for individual tasks where additional detail materially improves delivery or session continuity. |
| `outcomes/` | Optional | Artefacts capturing established knowledge, decisions, comparisons, designs, measurements, prototypes and verification evidence. |

The workspace must enable an agent to resume delivery without access to previous conversations.

## 5. Specification structure

Every `spec.md` follows this template:

```markdown
# Specification — [Name]

**State:** Todo | In progress | Complete

**Milestone:** [Milestone name](/docs/project/design.md#roadmap)

## Intent

A concise statement describing the intended change
and why it matters.

## Requirements

- The system shall...
- When..., the system shall...
- If..., then the system shall...

## Tasks

- [ ] T1 — Intended incremental outcome.
- [ ] T2 — Intended incremental outcome.
- [ ] T3 — [Intended incremental outcome](./tasks/task-name.md).

## Outcomes

- [Outcome name](./outcomes/example.md) — Description
  of the established knowledge or supporting artefact.
```

- A specification must reference the project milestone it contributes towards. Link to the Roadmap section (`/docs/project/design.md#roadmap`) and identify the milestone by name, not by number or state, so the link remains valid when milestone ordering or state changes. If a milestone is renamed, update the specifications that cite it.
- Multiple specifications may contribute towards a milestone. Completing a specification does not necessarily complete its milestone.
- The Outcomes section may initially be empty or indicate that no outcome artefacts have been established.
- Do not duplicate project-level goals, non-goals or guiding principles within specifications.

## 6. Specification language

EARS (Easy Approach to Requirements Syntax) is the established foundation for specification requirements, not an optional alternative.

- Requirements must be expressed using appropriate EARS patterns.
- Requirements must be independently verifiable.
- Do not introduce separate acceptance criteria that duplicate requirements.
- Requirements collectively define the conditions under which the specification can be considered complete.
- Tasks are not required to map to individual requirements. The implementation approach considers the specification holistically.

## 7. Implementation approaches

Requirements establish obligations. An implementation approach is the agent's current understanding of how those obligations can most effectively be satisfied.

- Do not require a standalone implementation plan, technical design or approach document for every specification.
- An approach may be:
  - expressed through the specification's task decomposition;
  - elaborated within a supporting task file where additional execution context is necessary;
  - captured as an outcome artefact where it represents an established technical decision, design or reusable body of knowledge;
  - realised directly through implementation where additional documentation provides no value.
- For example, `outcomes/filesystem-model.md` may establish a technical approach that informs multiple subsequent tasks. Do not require that approach to be duplicated across task files or mapped to individual requirements.
- Implementation approaches are adaptive. Agents may reconsider and refine them as knowledge emerges, provided specification intent, requirements and established standards remain satisfied.
- Do not treat an approach as another set of immutable requirements.

## 8. Tasks

Tasks are maintained within `spec.md`. Each task must have:

- A stable, specification-scoped identifier.
- A concise, outcome-oriented statement.
- A completion state.
- An optional link to a supporting task file.

Standards:

- Task identifiers establish identity, not priority, execution order or dependencies.
- Tasks describe meaningful incremental outcomes, not open-ended activities.
- Where analytical work is required, the task must establish knowledge, resolve uncertainty or produce an actionable outcome that advances specification delivery.
- Task files are optional. Do not create an independent file for every task.
- The specification remains the canonical source of task state.

Prefer:

- Establish platform-specific installation constraints.
- Establish a reproducible performance baseline.
- Determine an appropriate filesystem change model.

Avoid:

- Investigate operating systems.
- Research performance.
- Explore filesystem options.

## 9. Outcome artefacts

Outcome artefacts are persistent, specification-scoped execution knowledge that can be consumed by subsequent tasks, agents and autonomous loop iterations.

They may take any appropriate format:

```
outcomes/
├── mac-vs-windows.md
├── architecture.svg
├── benchmark.csv
├── compatibility.json
├── verification.md
└── prototype/
```

- Do not impose a universal Markdown template or consolidate all outcomes into a single `outcomes.md`.
- Outcome artefacts must capture actionable knowledge rather than chronological accounts of activity.
- Maintain a lightweight index within `spec.md` linking to available outcome artefacts and describing their relevance.
- Agents use the index to discover and selectively consume relevant context. Do not require agents to load every outcome artefact for every task.
- Do not require a one-to-one relationship between requirements, tasks and outcome artefacts.
- Where an outcome is adequately expressed through implementation, tests or durable documentation, do not duplicate it unnecessarily.

## 10. Autonomous execution

The specification workspace is the entry point for autonomous execution. An autonomous loop is instructed to deliver the active specification, rather than mechanically process its task list.

External tooling starts each iteration by invoking `/.local/agent/prompt.md`. The prompt:

- names the active specification by path;
- instructs the agent to deliver that specification following this section, without restating these standards;
- ends with the promotion check described in section 11.

The prompt is a thin, disposable pointer. It holds no knowledge that is not in the active `spec.md` or in durable documentation. Only one specification is active at a time. Whoever activates a specification updates the prompt to name it.

Each iteration should:

1. Read the active `spec.md`.
2. Consume the relevant project design, engineering standards and agent guidance.
3. Establish the current repository state.
4. Discover and consume relevant task files and outcome artefacts.
5. Reassess the specification holistically.
6. Determine the most appropriate work to undertake.
7. Execute and validate meaningful incremental outcomes.
8. Persist established knowledge and supporting artefacts.
9. Update task and specification state.
10. Determine whether the specification requirements have been satisfied.

Standards:

- Agents may undertake tasks in the order they determine to be most appropriate. Task ordering is guidance, not an execution constraint.
- Agents may introduce, refine, reorder, consolidate, split or remove tasks as understanding evolves.
- Do not require one task per iteration.
- Each iteration must leave the repository and specification workspace in a coherent, resumable state.
- The agent instance is disposable. The specification workspace retains continuity.

## 11. Completion and autonomy boundaries

- Specification completion is determined by demonstrable requirement satisfaction, not exhaustion of the task list.
- Agents are empowered to make routine engineering decisions, execute tests, validate outcomes and adapt their approach autonomously.
- Human intervention is exceptional and reserved for genuine blockers, material changes to agreed intent or requirements, and decisions exceeding authorised boundaries.
- Agents must not silently weaken requirements or modify specification intent to accommodate implementation difficulties.
- Authorised boundaries: everything inside the specification's scope is autonomous, except that an agent must obtain human approval to:
  - change specification intent or requirements;
  - edit `design.md` goals, non-goals or milestones;
  - take actions outside the repository or that are irreversible, such as pushing, publishing or deleting data;
  - add new external dependencies or services;
  - make changes with security, credential or cost implications.
- Enduring knowledge must be promoted into the appropriate durable documentation rather than retained solely within a specification workspace.
- Promote knowledge as soon as it is established, and check again before declaring the specification complete. Promote by kind:
  - changes to project intent go to `/docs/project/design.md`;
  - engineering conventions and technical decisions go to `/docs/standards/`;
  - general agent operating guidance goes to `/docs/agents/`;
  - precise knowledge about one part of the repository goes to the nearest `AGENTS.md` (with its `CLAUDE.md` pointer) in that directory;
  - knowledge that fits none of these stays in the workspace.
- Local execution state may reference durable project documentation. Durable project documentation must never depend on transient local execution state.
- It must be possible to discard the entire `.local/` directory, including `/.local/agent/prompt.md`, without losing canonical project knowledge.

## 12. Guiding intent

A contributor or agent should be able to establish the project's purpose, boundaries, ambitions, progress and future direction by reading a single project design document.

Express intent at progressively narrower levels of scope:

**Project design → Milestone → Specification → Task → Implementation**

Introduce detail only where it provides value.

A repository retains the knowledge required to continue the project, not the working state of every contributor who has worked on it.

## 13. Applying these standards

- Integrate these principles with existing repository and agent contribution standards rather than treating them as an independent framework.
- Preserve the distinction between human-and-agent-friendly documentation and concise agent-specific guidance, and maintain cross-references between them.
- Do not introduce additional documentation structures or process ceremony without establishing their value.

## Open items

None currently recorded.

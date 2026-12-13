<!-- standards-version: v0.5 -->
# Conformance checklist

`scripts/audit.py --check` runs the mechanical checks. Do the manual checks by
reading.

## Mechanical (audit.py)

| ID | Check |
| --- | --- |
| S1 | `AGENTS.md` exists at the root |
| S2 | Root `CLAUDE.md` exists and is a thin pointer to `AGENTS.md` |
| S3 | `docs/project/design.md` exists |
| S4 | `design.md` has Context, Goals, Non-goals, Guiding principles, Success statement, Roadmap |
| S5 | Roadmap milestones use `### MS n — Name — State` with a valid state |
| S6 | `.local/` is excluded from version control |
| S7 | `docs/agents/autonomous-loop.md` matches the bundled reference (without leading comments) |
| S8 | Nested `CLAUDE.md` files are thin pointers to the `AGENTS.md` beside them |
| S9 | Every spec under `.local/specs/` has `spec.md` |
| S10 | Each `spec.md` has the template sections and a valid state |
| S11 | Each `spec.md` links a milestone that exists in the Roadmap, by name |
| S12 | `prompt.md`, if present, names a spec that exists |
| S13 | Durable docs (outside `.local/`) do not link into `.local/` |
| S14 | No competing structures: roadmap, plan, TODO or task files outside the standard locations |
| S15 | `docs/standards/agentic-project-standards.md` exists |
| S16 | The installed standards match the bundled canonical content |

## Manual

- `design.md` Context is one cohesive story, not separate problem and opportunity statements.
- Milestones carry no goals, dependencies, acceptance criteria, estimates or assignees.
- Root `AGENTS.md` links onward rather than restating.
- No fact is held in two places.
- Requirements use EARS and are independently verifiable; tasks are
  outcome-oriented.
- Nothing durable would be lost by deleting `.local/`.
- Old rule files were reduced to pointers or removed, and no link is dangling
  (`--problems` shows zero dangling links that the migration caused).
- Every section of every split or folded file is accounted for: at a named
  destination, or deliberately dropped with a reason.
- Old task and plan sources were retired or reduced to pointers, and no running
  tool still reads one that was removed.
- Duplicated agent definitions and rules were resolved to one owner, or the
  duplication was a recorded decision.
- The user has read and approved `design.md`, including goals, non-goals and
  milestones.

A repository adopts the standard when every mechanical check passes or has a
recorded reason, and the manual checks hold.

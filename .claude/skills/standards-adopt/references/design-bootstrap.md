<!-- standards-version: v0.7 -->
# Establishing the initial design file

`docs/project/design.md` is the single document that lets someone understand the
project's purpose, boundaries, ambitions, progress and direction. It is
lightweight and stakeholder-friendly. This is the user's document: you help them
find the words, you do not decide the project's intent.

Editing goals, non-goals and milestones needs human approval (an agent may update a milestone's state). Everything below is
a draft the user confirms.

## 1. Mine what exists

Before asking anything, read for raw material:

- README, project descriptions, package metadata;
- roadmaps, plans, release notes, changelogs;
- issue and milestone exports, if the user shares them;
- architecture docs and contributing guides;
- existing `AGENTS.md` / `CLAUDE.md` statements of purpose;
- task lists (they reveal what the project is actually trying to do).

Pull out: why the project exists, who it is for, what it is not, principles
people already follow, where it is headed, and what is in flight.

Show the user a short summary of what you found and where. Ask what is missing
or wrong before drafting.

## 2. Interview section by section

Ask a few questions at a time, not a form. Offer your draft from the mined
material and let them correct it. Skip a question the files already answer well.

| Section | What it is | Questions |
| --- | --- | --- |
| **Context** | One cohesive story: current circumstances, the problem or opportunity, the desired future, why it matters. Not separate problem and opportunity statements | What is the situation today? What is wrong or possible? What should be different, and why does that matter? Who benefits? |
| **Goals** | Enduring outcomes the project intends to achieve | What must be true for you to call this a success in a year? What are you unwilling to give up? |
| **Non-goals** | Outcomes deliberately excluded | What do people ask for that you will not do? What is tempting but out of scope? |
| **Guiding principles** | Project-specific principles that guide decisions and trade-offs, without repeating general engineering standards | When two good options conflict, what wins? What have you learned not to compromise on? |
| **Success statement** | A concise narrative of the long-term state when the project succeeds | Describe the project when it has succeeded. What is true, and who says so? |
| **Roadmap** | Lightweight milestones in natural order | What are the stages, as outcomes? What is in flight now? What comes after? |

## 3. Draft the milestones

Milestones are outcomes, not plans.

- Format: `### MS 1 — [Name] — [State]`, then one or two sentences of intended
  outcome and why it matters. States: `Todo`, `In progress`, `Complete`.
- Stakeholder-friendly and implementation-agnostic. No goals, dependencies,
  acceptance criteria, plans, estimates or assignees per milestone.
- Order is the anticipated progression, not a dependency chain.
- Completion means the outcome is realised, not that tasks are done.
- Source them from old roadmaps and plans. A roadmap with 40 line items is
  usually 3 to 6 milestones: group by the outcome each set achieves.
- Mark states honestly from the evidence: what exists is `Complete`, what is being
  worked is `In progress`. Ask when unsure.
- Do not create separate roadmap or milestone documents.

## 4. Draft, review, revise

1. Write the full draft from [scaffold.md](scaffold.md)'s skeleton using the user's
   answers, keeping their wording where possible.
2. Show it whole and invite blunt edits. Expect two or three rounds.
3. Mark anything you inferred rather than were told, so the user checks it.
4. Where they are not ready, leave the heading with a `To be confirmed` line. A
   truthful gap is better than a confident invention.
5. Write the file only after they approve the draft.

## 5. Afterwards

- Old roadmaps and plans whose content now lives in `design.md` are candidates
  for retirement in the relocation step. Do not remove them yet.
- Specs created later link to milestones by name, so milestone names should be
  ones the user is happy to keep. Renaming a milestone means updating every spec
  that cites it.
- Say what happens next: tasks become specs ([task-consolidation.md](task-consolidation.md)).

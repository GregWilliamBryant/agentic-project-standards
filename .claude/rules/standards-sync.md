# Keep standards copies in sync

`docs/standards/agentic-project-standards.md` is the single source of truth for content. The HTML handbook
renders it and the bundled asset copies it. All three must always say the same
thing.

- `docs/standards/agentic-project-standards.md` — markdown, canonical for content; edit this first
- `.claude/skills/standards-adopt/assets/agentic-project-standards.md` — a
  verbatim copy of `docs/standards/agentic-project-standards.md`, which the skill installs
  into other repos at the same path. Refresh it with
  `cp docs/standards/agentic-project-standards.md .claude/skills/standards-adopt/assets/agentic-project-standards.md`.
- `docs/agents/autonomous-loop.md` — the installed loop guidance: the skill's
  `references/autonomous-loop.md` without its two leading comment lines. Refresh it with
  `tail -n +3 .claude/skills/standards-adopt/references/autonomous-loop.md > docs/agents/autonomous-loop.md`.
  `python3 .claude/skills/standards-adopt/scripts/audit.py . --check` (S7) verifies it.
- `docs/standards/agentic-project-standards.html` — the HTML handbook (table of contents, diagrams,
  annotated blocks). Hand-patched; local file, not published.

There is deliberately no markdown → HTML build pipeline. Sync by hand.
`scripts/check-sync.py` only checks for drift; it never rewrites anything.

## When changing the standards

1. Edit `docs/standards/agentic-project-standards.md`.
2. Copy `docs/standards/agentic-project-standards.md` over the bundled asset (see above). Apply the equivalent
   change to `docs/standards/agentic-project-standards.html` in the same turn (same wording, same
   section order and numbering), and update any diagram or annotation the change
   affects.
3. Bump the version/status line in every copy when the content meaningfully
   changes.
4. Run `python3 scripts/check-sync.py`. It must exit 0 before you finish. Fix
   the HTML, never the markdown, to make it pass, unless you meant to change the
   standard.
5. Never leave one copy ahead of the others. If a change can't be applied to
   all three, say so explicitly.

## Skills derived from the standard

`.claude/skills/{standards-adopt,spec-new,spec-set}/references/*.md` restate parts
of the standard as working procedure. Each starts with
`<!-- standards-version: vX.Y -->`.

When the standard changes, review every reference the change touches, update it,
and restamp **all** references to the new version. `check-sync.py` fails if a
stamp does not match the standards version. A restamp means you reviewed it, so
do not restamp blindly.

The skills are installed globally by symlink into `~/.claude/skills/`. The repo
copy is the only copy; never edit through the symlink target elsewhere.

## Content-only differences allowed

Presentation (CSS, layout, diagrams, captions and labels in place of list
lead-ins, the footer note, extra explanatory sections in the handbook) may
differ. Wording, structure and meaning of the standard must not. The checker
compares every statement in `docs/standards/agentic-project-standards.md` against the handbook and ignores
list lead-ins ending in a colon; it does not detect extra or contradictory
content in the HTML, so review the handbook's added sections by eye when the
related standard changes.

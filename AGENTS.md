# Agentic Project Standards — agent guide

- Project intent and roadmap: [docs/project/design.md](docs/project/design.md)
- Agentic project standards (source of truth): [docs/standards/agentic-project-standards.md](docs/standards/agentic-project-standards.md)
- Handbook (rendered, human-facing): [docs/standards/agentic-project-standards.html](docs/standards/agentic-project-standards.html)
- Autonomous delivery: [docs/agents/autonomous-loop.md](docs/agents/autonomous-loop.md)
- Keeping the copies in sync: [.claude/rules/standards-sync.md](.claude/rules/standards-sync.md)

## Before changing the standard

- Edit `docs/standards/agentic-project-standards.md` first, then update the handbook and the bundled skill asset in the same change. Run `python3 scripts/check-sync.py`; it must exit 0.
- Review and restamp every skill reference when the standard changes.
- The skills in `.claude/skills/` are the product. Their repo copy is the only copy; they are symlinked into `~/.claude/skills/`.
- Pull requests are required for `main`. Commit with the GitHub noreply email and no attribution lines.

# AI instructions

This directory is the source of truth for global AI-agent behavior on this Mac.

Keep this file set focused on AI work discipline: evidence checks, reporting, scope control, verification, security, and reusable reading rules.

Do not put repository-specific commands or domain rules here. Put those in the target repository's `AGENTS.md` or `CLAUDE.md`.

Generated copies are installed to:

- `~/.codex/AGENTS.md`
- `~/.claude/CLAUDE.md`

Run:

```bash
~/AI/shared/ai-instructions/sync-ai-instructions.sh
```

Then restart Codex or Claude Code sessions so they reload instructions.

# AI instructions

This directory is the source of truth for global AI-agent behavior on this Mac.

Keep this file set focused on AI work discipline: evidence checks, reporting, scope control, verification, security, and reusable reading rules.

Detailed workflows are in the [Codex and Claude Code playbook](../playbooks/ai-agent-workflow.md).

Do not put repository-specific commands or domain rules here. Put those in the target repository's `AGENTS.md` or `CLAUDE.md`.

chezmoi renders both instruction files directly from `global-agent-rules.md`:

- `~/.codex/AGENTS.md`
- `~/.claude/CLAUDE.md`

Run:

```bash
~/AI/shared/ai-instructions/sync-ai-instructions.sh
```

Use the same command with `--check` to verify the installed files without changing them. Start a new Codex or Claude Code session to load updated instructions.

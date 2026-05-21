# dotfiles

Personal dotfiles and machine setup for macOS, Windows, WSL, and AI coding tools.

Managed with [chezmoi](https://www.chezmoi.io/).

## What is included

- Global AI agent rules for Codex and Claude Code
- AI learning/playbook/checklist structure
- MacBook M5 Pro Brewfile and setup notes
- Homebrew-first install policy

## What must never be committed

- SSH private keys
- API keys, tokens, cookies, credentials
- `.env` files
- FTP/FFFTP exports
- database dumps
- Codex/Claude auth files or session logs

## First install on a new Mac

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
brew install chezmoi gitleaks
chezmoi init git@github.com:m-shogo/dotfiles.git
chezmoi diff
chezmoi apply
```

Then run:

```bash
~/AI/shared/ai-instructions/sync-ai-instructions.sh
brew-check
```

## Daily workflow

```bash
chezmoi diff
chezmoi cd
gitleaks detect --source . --redact
```

Commit and push only after reviewing diffs and secret scan results.

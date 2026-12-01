# Setup New Mac From Dotfiles

Use this on a new Mac to restore the shared AI and setup environment.

## Source of truth

This dotfiles repository is the source of truth for reusable Mac setup.

```text
dotfiles repo
→ chezmoi apply
→ ~/AI/shared/...
→ ~/.codex/AGENTS.md and ~/.claude/CLAUDE.md
→ project repos read global rules plus their own AGENTS.md / CLAUDE.md
```

Project-specific commands, domain rules, and prohibitions belong in each repository's `AGENTS.md` or `CLAUDE.md`, not in the global rules.

## 1. Install Homebrew

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

Then enable Homebrew in the shell if the installer asks you to.

## 2. Install bootstrap tools

```bash
brew install chezmoi gitleaks
```

## 3. Choose how to access GitHub

```bash
ssh -T git@github.com
```

Expected:

```text
Hi m-shogo! You've successfully authenticated, but GitHub does not provide shell access.
```

For a public repository, HTTPS also works without signing in. For a private repository using SSH, register the new Mac’s public key first.

## 4. Initialize dotfiles

```bash
chezmoi --source "$HOME/Developer/personal/dotfiles" init git@github.com:m-shogo/dotfiles.git
# If the repository is public and SSH is not configured:
# chezmoi --source "$HOME/Developer/personal/dotfiles" init https://github.com/m-shogo/dotfiles.git
```

Set `sourceDir` in `~/.config/chezmoi/chezmoi.toml` to the absolute path of `~/Developer/personal/dotfiles`. Keep any existing configuration entries and verify the path with `chezmoi source-path`.

## 5. Review before applying

```bash
chezmoi diff
```

Only continue if the diff looks safe.

## 6. Apply dotfiles

```bash
chezmoi apply
```

## 7. Sync AI global instructions

```bash
~/AI/shared/ai-instructions/sync-ai-instructions.sh
```

This updates:

```text
~/.codex/AGENTS.md
~/.claude/CLAUDE.md
```

These files give Codex and Claude Code the shared work discipline. Individual repositories should add only their own rules on top.

## 8. Install Homebrew packages from Brewfile

```bash
brew bundle install --no-upgrade --file ~/AI/shared/setups/macbook-m5pro/Brewfile
```

If an installed app matches the cask, use `brew install --cask --adopt <cask>` to register it. Some casks need administrator authentication in Terminal. If Bundle reports failures, use `brew bundle check --verbose --no-upgrade --file ~/AI/shared/setups/macbook-m5pro/Brewfile` to see what is pending.

When adding apps or developer tools later, check Homebrew first, update this Brewfile when appropriate, and run `~/.local/bin/brew-check`.

## 9. Verify setup

```bash
~/.local/bin/brew-check
chezmoi diff
```

Expected:

```text
OK: Brewfile entries are installed.
OK: Homebrew is ready.
```

## Ongoing learning loop

When an AI agent repeats a mistake or learns a reusable workflow:

```text
one-time lesson
→ ~/AI/shared/learning/lessons-learned.md
→ checklist or playbook if it repeats
→ project AGENTS.md / CLAUDE.md for repo-specific rules
→ global-agent-rules.md only after approval
```

This keeps global rules short while still letting the setup improve over time.

## Notes

- Do not restore SSH private keys from dotfiles.
- Create new SSH keys per machine or migrate them manually through a secure method.
- Do not add Codex/Claude auth files or session logs to dotfiles.

## Maintenance and recovery

- Keep chezmoi as the source for home-directory configuration and the Brewfile as the list of explicitly required packages. Homebrew resolves current package versions and dependencies when restoring the list. Keep project runtime versions in each project's tool configuration and dependencies in its lockfile.
- Review incoming Git changes and `chezmoi diff` before applying them. Run package upgrades separately from configuration restores so each change can be checked on its own.
- For a cask rename or retirement, verify the replacement in Homebrew. Adopt the existing app if it matches the replacement cask, check that the replacement works, and review the old app separately before removing it. Use `brew bundle cleanup` without `--force` to preview removals when needed.
- After changing this playbook or the source layout, test the chezmoi restore against an empty temporary destination and confirm a second apply has no pending changes. Keep authentication and user data in their own backup or recovery workflows.

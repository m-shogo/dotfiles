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
brew install chezmoi gitleaks gh
```

## 3. Sign in to GitHub

Start with the personal account. Keep the personal account active for routine `gh` commands. Register each work account separately using the company's approved method. For GitHub CLI HTTPS, verify the logged-in accounts with `gh auth status`; never copy tokens or key material into the dotfiles repository.

```bash
gh auth login --hostname github.com --git-protocol https --web
gh auth status
```

## 4. Initialize dotfiles

```bash
source_dir="$HOME/Developer/personal/dotfiles"
mkdir -p "$(dirname "$source_dir")"
chezmoi --source "$source_dir" init https://github.com/m-shogo/dotfiles.git
```

Before running Git against a private dotfiles repo, use the account-specific authentication in [the Git recovery playbook](setup-git-accounts.md). Set `sourceDir` in `~/.config/chezmoi/chezmoi.toml` to the absolute path of `~/Developer/personal/dotfiles`. Keep existing configuration entries and verify with `chezmoi source-path`.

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
(cd "$HOME" && mise install)
```

If an installed app matches the cask, use `brew install --cask --adopt <cask>` to register it. Some casks need administrator authentication in Terminal. If Bundle reports failures, use `brew bundle check --verbose --no-upgrade --file ~/AI/shared/setups/macbook-m5pro/Brewfile` to see what is pending.

For previously used Mac App Store apps, use [the App Store list](../setups/macbook-m5pro/manual-installs.md) after signing in with the Apple Account that acquired them.

When adding apps or developer tools later, check Homebrew first, update this Brewfile when appropriate, and run `~/.local/bin/brew-check`.

## 9. Restore Git profiles and verify setup

Use [the Git recovery playbook](setup-git-accounts.md) to restore the personal profile and a profile for each approved company. Verify both the author and remote access from the correct folder. Confirm the default GitHub CLI account has been switched back to the personal account.

Restore Dock auto-hide and install the Finder toolbar app:

```bash
~/.local/bin/restore-mac-preferences
```

In Finder, open `~/Applications` and hold Command while dragging `フォルダのパスをコピー.app` to the Finder toolbar. Click it to copy the current folder's absolute path, and allow it to control Finder if macOS prompts. The Finder path bar is enabled on the next Finder launch if its setting changed.

If needed, restore the macOS screenshot destination via Screenshot → Options → Other Location and select `~/Downloads/_screenshots`.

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

## Data backup

- The dotfiles Git repository is for reusable settings. Uncommitted work, local files, and app data need their own backup.
- Set up an approved encrypted Time Machine destination for personal data. Follow company policies for work data and verify which folders the destination covers.
- Check that the backup finished with `tmutil latestbackup` or the Time Machine menu. Restore a test file to an alternate folder and compare the restored contents.
- Keep recovery instructions and backup passwords in an approved password manager. Sign in again to GitHub, Codex and Claude Code as needed after a restore.

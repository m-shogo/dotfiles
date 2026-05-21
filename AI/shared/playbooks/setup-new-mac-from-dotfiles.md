# Setup New Mac From Dotfiles

Use this on a new Mac to restore the shared AI and setup environment.

## 1. Install Homebrew

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

Then enable Homebrew in the shell if the installer asks you to.

## 2. Install bootstrap tools

```bash
brew install chezmoi gitleaks
```

## 3. Confirm GitHub SSH access

```bash
ssh -T git@github.com
```

Expected:

```text
Hi m-shogo! You've successfully authenticated, but GitHub does not provide shell access.
```

If SSH is not ready, add the new Mac's public key to GitHub first.

## 4. Initialize dotfiles

```bash
chezmoi init git@github.com:m-shogo/dotfiles.git
```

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

## 8. Install Homebrew packages from Brewfile

```bash
brew bundle --file ~/AI/shared/setups/macbook-m5pro/Brewfile
```

## 9. Verify setup

```bash
brew-check
chezmoi diff
```

Expected:

```text
OK: Brewfile entries are installed.
OK: /Applications apps are Homebrew-managed or explicitly ignored.
Your system is ready to brew.
```

## Notes

- Do not restore SSH private keys from dotfiles.
- Create new SSH keys per machine or migrate them manually through a secure method.
- Do not add Codex/Claude auth files or session logs to dotfiles.

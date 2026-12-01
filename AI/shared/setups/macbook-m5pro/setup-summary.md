# MacBook M5 Pro setup summary

## Current runtime setup

- Node.js and pnpm are managed by mise. The defaults in `~/.config/mise/config.toml` are Node.js 24.23.0 and pnpm 11.29.0; npm comes with Node. A project's mise configuration, Node version file, or `packageManager` can select another version.
- Use mise for development Node.js at every major version, including Node 26. To run the version previously installed through Homebrew without changing the default, use `mise exec node@26.13.1 -- node --version`.
- The older project versions verified against repository metadata are Node.js 22.23.1 and pnpm 11.1.2 / 10.26.2. These are available side by side and should only be used where requested by the project.
- Homebrew supplies PHP 8.6, Composer, Python 3.15, and the optional compatibility formula `php@8.5`. Use the alternate PHP on a per-project basis with `PATH="$(brew --prefix php@8.5)/bin:$PATH" composer …`. Python 3.12 is also available in mise for repositories whose CI declares it. Run `mise exec python@3.12 -- python -m venv .venv` in those projects and install their requirements in that virtual environment.
- WordPress repositories using Docker Compose define their own PHP, database and service versions, including WordPress images based on PHP 8.3. Review `docker compose config --services` inside the repo before starting services.

```bash
mise install
# Only when restoring the older project tool versions:
mise install node@22.23.1 pnpm@11.1.2 pnpm@10.26.2 python@3.12
```

## May 2026 stack snapshot

- Homebrew 5.1.11
- Node.js 24.15.0 via mise
- npm 11.14.1
- pnpm 11.1.2 via Corepack
- PHP 8.5.6
- Composer 2.9.7
- Docker Desktop 4.72.0
- Docker Engine 29.4.2
- Git 2.54.0
- GitHub CLI 2.92.0
- Claude Code 2.1.133
- Claude Desktop 1.7196.3
- Codex Desktop 26.513.31313
- bat 0.26.1
- eza 0.23.4
- git-delta 0.19.2
- HTTPie 3.2.4
- tlrc 1.13.0, exposed as `tldr`
- Atuin 18.16.1

## Shell setup

- Homebrew shellenv is loaded from `~/.zprofile`
- mise, zoxide, direnv, and atuin are initialized from `~/.zshrc`
- Git diffs use git-delta via global Git config

## May 2026 GUI app snapshot

- Docker Desktop
- Claude
- Codex
- Visual Studio Code
- Ghostty
- Raycast
- Rectangle
- Google Chrome 148.0.7778.168
- Firefox 150.0.2
- Figma 126.3.12
- Stats 2.12.13
- AppCleaner 3.6.8
- AltTab 10.12.0
- Shottr 1.9.1

## App recovery

Use the main Brewfile for Homebrew apps including Comfy Desktop. See [App Store and manual installs](./manual-installs.md) for account-specific recovery and [the App Store Brewfile](./Brewfile.appstore) for previously used apps available through the Mac App Store.

## Worklogs

- [2026-05-19 worklog](./2026-05-19-worklog.md)

## Workspace layout

- `~/Developer`: Real Git repositories and development projects.
- `~/AI`: AI tool notes, setup docs, prompts, and generated outputs.
- `~/AI/shared/setups/macbook-m5pro`: This setup record.

## Global AI instructions

- Source of truth: `~/AI/shared/ai-instructions/global-agent-rules.md`
- Cross-project learning log: `~/AI/shared/learning/lessons-learned.md`
- Reusable workflows: `~/AI/shared/playbooks/`
- Repeatable checks: `~/AI/shared/checklists/`
- Codex global guidance: `~/.codex/AGENTS.md`
- Claude Code user memory: `~/.claude/CLAUDE.md`
- Sync command: `~/AI/shared/ai-instructions/sync-ai-instructions.sh`
- OpenAI Docs MCP is configured for Codex and Claude Code as `openaiDeveloperDocs`.

## Homebrew management

- [Homebrew-first policy](./homebrew-policy.md)
- [Monthly maintenance](./monthly-maintenance.md)
- [Manual installs](./manual-installs.md)
- Run `~/.local/bin/brew-check` after installing apps or developer tools.

## Rebuild command

```bash
brew bundle install --no-upgrade --file ~/AI/shared/setups/macbook-m5pro/Brewfile
```

## Dotfiles

Dotfiles are managed with chezmoi and stored in:

```text
git@github.com:m-shogo/dotfiles.git
```

Restore flow:

```bash
brew install chezmoi gitleaks
chezmoi --source "$HOME/Developer/personal/dotfiles" init git@github.com:m-shogo/dotfiles.git
# ~/.config/chezmoi/chezmoi.toml に sourceDir として上記の絶対パスを設定する。
chezmoi diff
chezmoi apply
```

Run secret scan before commits:

```bash
gitleaks dir ~/Developer/personal/dotfiles --redact --no-banner
```

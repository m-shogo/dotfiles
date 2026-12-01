# Homebrew-first install policy

## Goal

Keep this Mac reproducible and easy to audit.

Default rule:

```text
If an app or developer tool can reasonably be installed with Homebrew, install it with Homebrew.
```

## For AI agents

Before installing anything:

1. Check Homebrew first:

```bash
brew search APP_NAME
brew info APP_NAME
brew info --cask APP_NAME
```

2. Prefer one of these:

```bash
~/.local/bin/brew-install --formula FORMULA
~/.local/bin/brew-install --cask CASK
```

3. The command records the package in the managed Brewfile and runs `brew-check`. Update the setup summary when the change affects the restore procedure:

```text
~/AI/shared/setups/macbook-m5pro/Brewfile
~/AI/shared/setups/macbook-m5pro/setup-summary.md
```

4. Run:

```bash
~/.local/bin/brew-check
brew doctor
```

## For manual installs

If you are about to download a `.dmg`, `.pkg`, or app from a website, check Homebrew first:

```bash
brew search APP_NAME
```

If Homebrew has it, use Homebrew.

If Homebrew does not have it, manual install is OK, but add a note to:

```text
~/AI/shared/setups/macbook-m5pro/manual-installs.md
```

## Exceptions

These do not need Homebrew management:

- Apple system apps.
- App Store-only apps.
- Company-provided installers.
- Drivers, VPNs, security agents, or MDM-managed tools.
- Apps that must self-update outside Homebrew for work reasons.

## Current check command

```bash
~/.local/bin/brew-check
```

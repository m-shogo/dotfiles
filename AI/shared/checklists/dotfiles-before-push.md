# Dotfiles Before Push Checklist

Use this before pushing changes to `m-shogo/dotfiles`.

## 1. Review chezmoi changes

```bash
chezmoi diff
```

Confirm the diff only contains intended dotfiles or safe AI setup files.

## 2. Enter the dotfiles repository

```bash
chezmoi cd
```

Expected repository:

```text
~/.local/share/chezmoi
```

## 3. Check Git status

```bash
git status --short
```

Confirm there are no unexpected files.

## 4. Run secret scan

```bash
gitleaks detect --source . --redact --no-git --no-banner
```

Expected:

```text
no leaks found
```

## 5. Commit and push

```bash
git add .
git commit -m "Update dotfiles"
git push
```

## Stop if you see

- SSH private keys
- `.env` files
- tokens or API keys
- FTP/FFFTP exports
- client data
- Codex or Claude auth/session files

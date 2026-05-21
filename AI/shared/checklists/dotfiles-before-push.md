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

## 4. Update README managed file list

```bash
./scripts/update-readme-managed-files.sh
```

Run this after adding, deleting, or moving managed files. It updates the generated managed-file list in `README.md`.

## 5. Run secret scan

```bash
gitleaks detect --source . --redact --no-git --no-banner
```

Expected:

```text
no leaks found
```

## 6. Commit and push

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

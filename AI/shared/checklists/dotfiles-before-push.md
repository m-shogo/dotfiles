# Dotfiles push前チェックリスト

`m-shogo/dotfiles` にpushする前に使います。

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
~/Developer/personal/dotfiles
```

## 3. Check Git status

```bash
git status --short
repo-check
```

Confirm there are no unexpected files.

## 4. Update README managed file list

```bash
./scripts/update-readme-managed-files.sh
```

Run this after adding, deleting, or moving managed files. It updates the generated managed-file list in `README.md`.

## 5. Verify a clean restore and scan for secrets

```bash
python3 scripts/verify-dotfiles.py
gitleaks dir . --redact --no-banner
```

Expected:

```text
no leaks found
```

GitHub Actions runs the same restore check and scans Git history with redaction.

## 6. Review learning promotion proposals

```bash
lessons-review --action-plan --limit 5
```

This is advisory. Do not auto-promote global rules; use the output to decide what should become a checklist, playbook, project rule, or approved global rule.

## 7. 日本語commitでpush

```bash
git add -- path/to/reviewed-file
git commit -m "dotfilesの運用ルールを更新"
git push
```

## 見つけたら止めるもの

- SSH private keys
- `.env` files
- tokens or API keys
- FTP/FFFTP exports
- client data
- Codex or Claude auth/session files

## GitHub 側の保護

`m-shogo/dotfiles` では GitHub の secret scanning、push protection、Dependabot アラートとセキュリティ更新を有効にします。既定ブランチは削除と非 fast-forward 更新を制限し、検証後の通常 push を月次メンテナンスに使います。Actions とサンプルの依存更新は Dependabot の PR で確認します。

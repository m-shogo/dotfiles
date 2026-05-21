# Safe To Commit Checklist

Use this before adding files to dotfiles or any repository that may be shared across machines.

## Safe to commit

- README files
- AI global rules without secrets
- playbooks and checklists
- Brewfile and package lists
- setup notes without tokens or passwords
- public SSH keys ending in `.pub`, only when intentionally needed
- templates without real credentials

## Do not commit

- SSH private keys
- `.env` files
- API keys, tokens, cookies, credentials
- FTP/FFFTP exports
- database dumps
- private client data
- auth files
- session logs
- local caches
- generated outputs containing private information

## Before commit

```bash
git status --short
gitleaks detect --source . --redact --no-git --no-banner
```

個人・dotfiles・AI管理リポジトリでは、プロジェクト固有の慣習がない限りcommit messageは日本語を基本にします。

迷ったらcommitせず、先に確認します。

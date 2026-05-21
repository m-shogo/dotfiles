# dotfiles

macOS・Windows・WSL・AI開発ツール用の個人dotfilesと環境セットアップ。

このリポジトリは [chezmoi](https://www.chezmoi.io/) で管理しています。

## 目的

- 新しいPCでも同じ開発環境を再現しやすくする
- Codex / Claude Code のグローバル指示を共有する
- Homebrew管理、AI学習ログ、セットアップ記録を安全に残す
- 秘密情報をGitに入れない

## 含まれているもの

- Codex / Claude Code 用のグローバルAIルール
- AI学習ログ、playbooks、checklists の構造
- MacBook M5 Pro 用 Brewfile とセットアップメモ
- Homebrew-first install policy

## AIメモの使い分け

```text
1回の気づき
→ ~/AI/shared/learning/lessons-learned.md

何度も使える良い手順
→ ~/AI/shared/playbooks/*.md

作業前後の確認
→ ~/AI/shared/checklists/*.md

そのrepoだけのルール
→ repo内 AGENTS.md / CLAUDE.md

全プロジェクト共通の事故防止
→ ~/AI/shared/ai-instructions/global-agent-rules.md
```

考え方:

```text
global-agent-rules.md
→ 固定の憲法。短く、強く、めったに変えない。

lessons-learned.md
→ ミス、良かった進め方、繰り返しの摩擦、長期的な好みを蓄積する場所。

playbooks/
→ 何度も使える良い作業手順。

checklists/
→ 作業前後に毎回確認したい項目。

repo内 AGENTS.md / CLAUDE.md
→ そのプロジェクトだけのルール。
```

昇格の流れ:

```text
lesson
→ playbook / checklist
→ project instructions
→ global rules candidate
→ user approval
→ global-agent-rules.md
```

グローバルルールは自動で書き換えません。必要になったら提案し、承認後に反映します。

## 絶対にcommitしないもの

- SSH秘密鍵
- API keys, tokens, cookies, credentials
- `.env` files
- FTP/FFFTP exports
- database dumps
- Codex / Claude auth files or session logs
- private client data

## 新しいMacでの初回セットアップ

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
brew install chezmoi gitleaks
chezmoi init git@github.com:m-shogo/dotfiles.git
chezmoi diff
chezmoi apply
```

その後:

```bash
~/AI/shared/ai-instructions/sync-ai-instructions.sh
brew-check
```

## 普段の運用

```bash
chezmoi diff
chezmoi cd
gitleaks detect --source . --redact --no-git --no-banner
```

差分とsecret scanを確認してからcommit/pushします。

```bash
git status
git add .
git commit -m "Update dotfiles"
git push
```

自動pushはまだ使いません。安全確認してから手動pushします。

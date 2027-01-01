# dotfiles

macOS・Windows・WSL・AI開発ツール用の個人dotfilesと環境セットアップ。

このリポジトリは [chezmoi](https://www.chezmoi.io/) で管理しています。

このMacでの編集元は `~/Developer/personal/dotfiles` です。通常は `chezmoi cd` で移動して編集します。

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

## 主要ドキュメント

- [AI 並列実行時の Mac 負荷点検](AI/shared/playbooks/check-mac-agent-load.md)
- [Codex・Claude Code の共通ルール](AI/shared/ai-instructions/global-agent-rules.md)と[作業手順](AI/shared/playbooks/ai-agent-workflow.md)

- [dotfiles push前チェックリスト](AI/shared/checklists/dotfiles-before-push.md)
- [commit安全確認チェックリスト](AI/shared/checklists/safe-to-commit.md)
- [新しいMac復元playbook](AI/shared/playbooks/setup-new-mac-from-dotfiles.md)

## 管理対象ファイル一覧

<!-- managed-files:start -->

以下は `scripts/update-readme-managed-files.sh` で自動更新されます。

```text
AI/README.md
AI/archive/.keep
AI/claude-code/README.md
AI/codex/README.md
AI/outputs/README.md
AI/outputs/docs/.keep
AI/outputs/exports/.keep
AI/outputs/images/.keep
AI/outputs/screenshots/.keep
AI/shared/README.md
AI/shared/ai-instructions/README.md
AI/shared/ai-instructions/executable_sync-ai-instructions.sh
AI/shared/ai-instructions/global-agent-rules.md
AI/shared/checklists/README.md
AI/shared/checklists/before-adding-files.md
AI/shared/checklists/dotfiles-before-push.md
AI/shared/checklists/js-ts-dependency-safety.md
AI/shared/checklists/safe-to-commit.md
AI/shared/checklists/sensitive-files.md
AI/shared/learning/README.md
AI/shared/learning/decisions.md
AI/shared/learning/lessons-learned.md
AI/shared/playbooks/README.md
AI/shared/playbooks/ai-agent-workflow.md
AI/shared/playbooks/check-mac-agent-load.md
AI/shared/playbooks/setup-git-accounts.md
AI/shared/playbooks/setup-js-ts-project.md
AI/shared/playbooks/setup-new-mac-from-dotfiles.md
AI/shared/playbooks/when-to-create-files.md
AI/shared/projects/mac-ai-ops/README.md
AI/shared/prompts/.keep
AI/shared/references/.keep
AI/shared/setups/macbook-m5pro/2026-05-19-worklog.md
AI/shared/setups/macbook-m5pro/Brewfile
AI/shared/setups/macbook-m5pro/Brewfile.appstore
AI/shared/setups/macbook-m5pro/copy-finder-path.applescript
AI/shared/setups/macbook-m5pro/directory-structure.md
AI/shared/setups/macbook-m5pro/homebrew-policy.md
AI/shared/setups/macbook-m5pro/manual-installs.md
AI/shared/setups/macbook-m5pro/monthly-maintenance.md
AI/shared/setups/macbook-m5pro/npm-supply-chain-policy.md
AI/shared/setups/macbook-m5pro/setup-summary.md
AI/shared/templates/.keep
AI/shared/templates/README.md
AI/shared/templates/js-ts-repo/AGENTS.md
AI/shared/templates/js-ts-repo/CLAUDE.md
AI/shared/templates/js-ts-repo/README.md
AI/shared/templates/js-ts-repo/browser-example/README.md
AI/shared/templates/js-ts-repo/browser-example/contact.spec.mjs
AI/shared/templates/js-ts-repo/browser-example/contact.visual.example.mjs
AI/shared/templates/js-ts-repo/browser-example/index.html
AI/shared/templates/js-ts-repo/browser-example/lighthouserc.cjs
AI/shared/templates/js-ts-repo/browser-example/package.json
AI/shared/templates/js-ts-repo/browser-example/playwright.config.mjs
AI/shared/templates/js-ts-repo/browser-example/pnpm-lock.yaml
AI/shared/templates/js-ts-repo/browser-example/server.mjs
AI/shared/templates/js-ts-repo/dot_editorconfig
AI/shared/templates/js-ts-repo/dot_env.example
AI/shared/templates/js-ts-repo/dot_github/dependabot.yml
AI/shared/templates/js-ts-repo/dot_github/workflows/ci.yml
AI/shared/templates/js-ts-repo/dot_gitignore
AI/shared/templates/js-ts-repo/dot_vscode/extensions.json
AI/shared/templates/js-ts-repo/dot_vscode/settings.json
AI/shared/templates/js-ts-repo/mise.toml
AI/shared/templates/js-ts-repo/optional/README.md
AI/shared/templates/js-ts-repo/optional/compose.wordpress.example.yml
AI/shared/templates/js-ts-repo/optional/contact.handlers.example.mjs
AI/shared/templates/js-ts-repo/optional/dot_devcontainer/devcontainer.json
AI/shared/templates/js-ts-repo/pnpm-workspace.yaml
Developer/README.md
Developer/personal/README.md
Developer/personal/_sandbox/README.md
dot_codex/AGENTS.md.tmpl
dot_config/mise/config.toml
dot_local/bin/executable_brew-check
dot_local/bin/executable_brew-install
dot_local/bin/executable_lessons-review
dot_local/bin/executable_repo-check
dot_local/bin/executable_repo-clone
dot_local/bin/executable_restore-mac-preferences
dot_zprofile
dot_zshrc
private_dot_claude/CLAUDE.md.tmpl
private_dot_npmrc
```
<!-- managed-files:end -->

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
→ lessons-review
→ playbook / checklist
→ project instructions
→ global rules candidate
→ user approval
→ global-agent-rules.md
```

`lessons-review` は自動レビュー・自動提案だけを行います。グローバルルールは自動で書き換えません。必要になったら提案し、承認後に反映します。

```bash
lessons-review --action-plan
lessons-review --repo boat-pon
lessons-review --monthly
```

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
chezmoi --source "$HOME/Developer/personal/dotfiles" init git@github.com:m-shogo/dotfiles.git
# ~/.config/chezmoi/chezmoi.toml に sourceDir として上記の絶対パスを設定する。
chezmoi diff
chezmoi apply
```

その後:

```bash
~/AI/shared/ai-instructions/sync-ai-instructions.sh
brew bundle install --no-upgrade --file ~/AI/shared/setups/macbook-m5pro/Brewfile
~/.local/bin/restore-mac-preferences
~/.local/bin/brew-check
```

## Mac の設定とアプリの復元

- `restore-mac-preferences` で Dock の自動非表示と Finder のパスバーを設定し、`~/Applications` に「フォルダのパスをコピー」を作成します。
- Finder のツールバーへアプリを **⌘ を押しながらドラッグ**します。以降はボタンをクリックすると、表示中のフォルダの絶対パスをコピーできます。初回に確認が出たら Finder の操作を許可します。ファイルのパスは Finder で選択し、`⌥⌘C` でコピーできます。
- Sourcetree、VS Code、Grok Build（旧 Cursor）、Steam、CapCut などは [Brewfile](AI/shared/setups/macbook-m5pro/Brewfile) から復元します。[App Store 用の一覧](AI/shared/setups/macbook-m5pro/Brewfile.appstore)と、Aseprite や Sill を含む[手動インストール手順](AI/shared/setups/macbook-m5pro/manual-installs.md)も用意しています。

## Node.js と pnpm

Node.js と pnpm は mise に統一します。Homebrew で mise を導入し、開発用の Node.js は mise で追加します。通常は管理対象の `~/.config/mise/config.toml` にある Node 24 と pnpm 11 が選ばれ、プロジェクトのバージョン指定があればそちらを優先します。

Node 26 を使う案件では、案件の指定バージョンを mise で導入してください。以前の Homebrew 版と同じバージョンを単発で使う例です。

```bash
mise install node@26.13.1
mise exec node@26.13.1 -- node --version
```

普段のシェルで選ばれる版は `mise which node` と `node --version` で確認できます。

## dotfiles の検証

GitHub Actions では一時ディレクトリに chezmoi を2回適用し、共通AI指示、ファイル権限、シェル構文、リポジトリ振り分けを確認します。Brewfileの解析と Git 履歴の秘密情報検査も実行します。

```bash
python3 scripts/verify-dotfiles.py
~/AI/shared/ai-instructions/sync-ai-instructions.sh --check
gitleaks dir . --redact --no-banner
```

## 普段の運用

```bash
chezmoi diff
chezmoi cd
./scripts/update-readme-managed-files.sh
gitleaks dir . --redact --no-banner
```

差分とsecret scanを確認してからcommit/pushします。

```bash
git status
git add -- path/to/reviewed-file
git commit -m "dotfilesの運用ルールを更新"
git push
```

自動pushはまだ使いません。安全確認してから手動pushします。

## chezmoi基本運用コマンドの意味

```bash
chezmoi diff
```

実際のホームディレクトリのファイルと、chezmoiで管理しているファイルの差分を確認します。変更を取り込む前・反映する前に必ず見ます。

```bash
chezmoi add <管理したいファイル>
```

ホームディレクトリ側のファイルをchezmoi管理に取り込みます。例:

```bash
chezmoi add ~/.zshrc
chezmoi add ~/AI/shared/ai-instructions/global-agent-rules.md
```

秘密情報、認証ファイル、セッションログ、FTPエクスポート、`.env` は追加しません。

```bash
chezmoi cd
```

chezmoiの管理repoへ移動します。このMacでは実体はここです。

```text
~/Developer/personal/dotfiles
```

```bash
./scripts/update-readme-managed-files.sh
gitleaks dir . --redact --no-banner
```

`update-readme-managed-files.sh` は、dotfiles repo内の管理対象ファイル一覧をREADMEへ反映します。追加・削除・移動があったらcommit前に実行します。

commit前に、dotfiles repoの中へ秘密情報が混ざっていないか検査します。`--redact` は検出時に値を伏せるための指定です。

```bash
git add -- path/to/reviewed-file
git commit -m "変更内容を日本語で短く書く"
git push
```

secret scanと差分確認が終わったあと、dotfiles repoへcommitしてGitHubにpushします。自動pushは使わず、内容を確認してから手動pushします。

## `~/AI` とdotfiles内の構造について

`~/AI` の実体と、dotfiles repo内の `AI/` は完全に同じ中身である必要はありません。

考え方:

```text
~/AI
→ 実際にAI作業で使う場所。生成物や一時ファイルも入る。

~/Developer/personal/dotfiles/AI
→ 他のPCにも共有・復元したい安全な骨組みと設定だけを入れる場所。
```

共有するもの:

```text
README
AIルール
学習ログ
playbooks/checklistsの骨組み
Brewfile
セットアップメモ
```

共有しないもの:

```text
outputs配下の生成物
archiveの中身
一時ファイル
認証情報
セッションログ
FTP/FFFTP exports
client data
```

空ディレクトリはGitに入らないため、復元したい空フォルダには `.keep` を置いています。

```text
AI/outputs/docs/.keep
AI/outputs/images/.keep
AI/shared/prompts/.keep
AI/shared/references/.keep
AI/shared/templates/.keep
AI/archive/.keep
```

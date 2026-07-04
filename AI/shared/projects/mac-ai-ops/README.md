# Mac AI Ops

Mac、Homebrew、dotfiles、Codex、Claude Code、AIの学習ログをまとめて運用するための入口です。

新しいAIセッションや別Macでは、まずこのファイルを読んでください。

## まず守ること

- 実際のGitリポジトリは `~/Developer` に置く。
- 個人リポジトリは `~/Developer/personal` に置く。
- Codiaの仕事リポジトリは `~/Developer/work/codia` に置く。
- AIメモ、セットアップ記録、生成物、運用知識は `~/AI` に置く。
- `~/Documents` にはソースリポジトリを作らない。
- 書き込み可能なcwdやsandbox許可を、配置してよい承認として扱わない。
- 時刻、所要時間、件数、残り時間は推測で答えず、必ず `date` や実測コマンドで確認する。
- グローバルAIルール、Git/SSH、セキュリティ設定、shell起動設定、Homebrew方針は勝手に変更しない。

## このMacの基本方針

- アプリや開発ツールは、できるだけHomebrewで管理する。
- dotfilesは `chezmoi` で管理し、共有してよいAI運用ファイルだけを入れる。
- dotfilesをpushする前に `gitleaks` で秘密情報を確認する。
- READMEとcommit messageは、個人・dotfiles・AI管理repoでは日本語を基本にする。
- JS/TSの新規個人repoは `pnpm` 優先。ただし既存repoではlockfileに従う。
- `npx`、`pnpm dlx`、`bunx`、`curl | bash` は downloaded code execution として扱い、原則確認する。
- npmは `min-release-age=7` を使う。global `ignore-scripts=true` は入れない。

## Codex / Claude Codeの使い方

- Claude Codeは作業担当。
- Codexは司令塔、レビュー、検証、採否判断、commit/push担当。
- Claudeにレビュー担当をさせない。
- Claudeへ投げる時は、cwd、変更範囲、禁止事項、検証コマンド、成果物を明確にする。
- Claudeが無音でも即停止しない。`git diff`、mtime、プロセス、検証結果で判断する。
- CodexとClaudeの返答全文を保存しすぎない。要点、差分、検証結果だけ残す。

詳しくは:

- `~/AI/shared/playbooks/claude-codex-collaboration.md`

## どこに残すか

- 一回の気づき、ミス、摩擦、良かった進め方:
  - `~/AI/shared/learning/lessons-learned.md`
- なぜそう決めたか:
  - `~/AI/shared/learning/decisions.md`
- 何度も使う手順:
  - `~/AI/shared/playbooks/`
- 作業前後の確認:
  - `~/AI/shared/checklists/`
- MacセットアップやHomebrewの記録:
  - `~/AI/shared/setups/macbook-m5pro/`
- このMac/AI運用プロジェクトの入口:
  - `~/AI/shared/projects/mac-ai-ops/README.md`
- 全AI共通の強い事故防止:
  - `~/AI/shared/ai-instructions/global-agent-rules.md`

## 月1メンテナンス

月1回、以下を確認します。

- `lessons-learned.md` に重複や古いものがないか。
- playbook/checklistへ昇格できる知識がないか。
- global rulesへ昇格すべき強い事故防止がないか。
- dotfilesに未commit、未push、秘密情報混入がないか。

使うコマンド:

```bash
lessons-review --monthly
lessons-review --action-plan
```

global rulesは自動で変更しません。必ず確認してから反映します。

## 今後の残し方

会話全文ではなく、次のAIが使える形で残します。

- 何を決めたか。
- なぜそうしたか。
- どこを見れば続きが分かるか。
- 同じミスを防ぐには何を見るか。
- 次にやることは何か。

迷ったら、まずここに短く追記するか、適切な `learning`、`playbooks`、`checklists` に分けます。

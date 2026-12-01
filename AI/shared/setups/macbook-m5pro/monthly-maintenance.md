# Mac 開発環境の月次メンテナンス

毎月、アプリ、開発ツール、フロントエンド用テンプレートと AI の作業手順を点検します。作業場所は `~/Developer/personal/dotfiles` です。

1. 実行前に `git status --short --branch`、`chezmoi status`、空き容量、Homebrew の状態を確認します。ローカルの変更がある場合は、その内容を保全したまま対象を見極めます。
2. Homebrew のパッケージ情報を更新し、`brew outdated --greedy --json=v2` と Brewfile を照合し、自動更新型の cask も確認します。公式のリリースノート、変更された要件、廃止や移行の有無を確認します。
3. 開いているアプリへの影響がなく、互換性を確認できた更新はパッケージを指定して適用します。利用中のアプリ、管理者認証が必要な作業、OS・開発ツールのメジャー更新、有料アプリやアカウントの操作はまとめて状況を伝えます。
4. Node.js と pnpm はプロジェクトの指定を優先します。個人用テンプレートの更新は、CI とローカルの両方で再現できる場合に行います。会社 repo、既存プロジェクトの lockfile やランタイム設定には、そのプロジェクトの依頼に沿って対応します。
5. 変更後に下記を実行し、対象ツールのバージョンや起動も確認します。関連する GitHub Actions は終了まで確認し、失敗は原因と復旧状況を記録します。
6. 再現に必要な Brewfile、テンプレート、手順、設定の変更だけを Git に残します。対象ファイルと秘密情報の検査結果を確認して、日本語のコミットで `m-shogo/dotfiles` へ push します。変更がない月は Git コミット不要です。

```bash
~/.local/bin/brew-check
brew bundle check --verbose --no-upgrade --file ~/AI/shared/setups/macbook-m5pro/Brewfile.appstore
python3 scripts/verify-dotfiles.py
~/AI/shared/ai-instructions/sync-ai-instructions.sh --check
gitleaks dir . --redact --no-banner
```

改善候補はこの手順やプロジェクトテンプレートに残せます。グローバル AI 指示の方針を変更するときは、変更案を確認してから反映します。Time Machine の実バックアップと復元テストは、指示があるまで保留です。

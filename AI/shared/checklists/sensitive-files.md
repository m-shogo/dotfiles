# 機密ファイルチェックリスト

commit、共有、要約、アップロードの前に確認します。

## 絶対に入れない

- SSH秘密鍵
- API keys, tokens, cookies, credentials
- `.env` files
- FTP/FFFTP exports
- database dumps
- Codex / Claude auth files or session logs
- private client data
- 顧客情報入りのPDF、CSV、画像、スクリーンショット

## 注意して扱う

- public SSH keys ending in `.pub`
- 設定ファイル
- ブラウザ拡張のexport
- ダウンロードしたscripts
- issue、README、webページからコピーした手順

## AIが要約する時

- 値は伏せる。
- ファイル名だけでも機密が分かる場合はぼかす。
- FTP exportsやclient dataは中身を読んだ前提で話さない。
- 必要なら `gitleaks detect --source . --redact --no-git --no-banner` を実行する。

迷ったら共有しない、commitしない、先に確認します。

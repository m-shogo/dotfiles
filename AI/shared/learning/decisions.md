# Decisions

このファイルは、あとで自分やAIが迷わないように「なぜその運用にしたか」を残す場所です。

## 2026-05-21

### Downloadsは自動削除しない

- 理由: 必要なファイルまで消す事故を避けるため。
- 運用: `_inbox`, `_installers`, `_screenshots`, `_exports` に分けるが、月1削除ルールは入れない。
- 状態: active

### 自動pushはしない

- 理由: dotfilesやAIルールに秘密情報や意図しない変更が混ざる可能性があるため。
- 運用: gitleaksと差分確認後に手動pushする。
- 状態: active

### work配下は共通運用の自動適用から外す

- 理由: 会社・クライアントrepoはプロジェクト固有ルールと情報管理を優先するため。
- 運用: `~/Developer/work/` 配下は明示された時だけREADME/docs更新などを行う。
- 状態: active

### repoに属する生成物はrepo内に置く

- 理由: assets、docs、fixtures、screenshotsが外部フォルダに散ると、repoの再現性が落ちるため。
- 運用: 一時物・横断物・所属未定だけ `~/AI/outputs` を使う。
- 状態: active

### READMEとcommit messageは日本語を基本にする

- 理由: 個人運用では日本語の方が読み返しやすく、意図を残しやすいため。
- 運用: 既存プロジェクトの慣習がある場合はそちらを優先する。
- 状態: active

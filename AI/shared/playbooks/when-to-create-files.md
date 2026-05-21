# ファイル作成の判断playbook

AIがファイルやディレクトリを作る前に使う判断手順です。

## 判断順

1. いまGit repo内で作業しているか確認する。
2. 作るものがそのrepoに属するか確認する。
3. 属するならrepo内の既存構造を読む。
4. 属さないなら `~/AI/outputs`、`~/AI/shared`、`~/AI/archive`、`~/Downloads/_inbox` のどれかに分ける。
5. 意味のあるファイル変更ならREADMEやdocs更新が必要か確認する。
6. commit候補なら機密ファイルチェックを通す。

## 置き場所の目安

```text
repo-owned source/assets/docs/fixtures/screenshots
→ repo内

temporary AI outputs
→ ~/AI/outputs

reusable workflow
→ ~/AI/shared/playbooks

repeatable check
→ ~/AI/shared/checklists

long-term decision reason
→ ~/AI/shared/learning/decisions.md

uncertain files
→ ~/AI/archive or ~/Downloads/_inbox
```

## 例外

ユーザーが明示した場合はその指示を優先します。会社・クライアントrepoでは、共通運用よりproject-local rulesを優先します。

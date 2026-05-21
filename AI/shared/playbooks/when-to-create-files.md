# ファイル作成の判断playbook

AIがファイルやディレクトリを作る前に使う判断手順です。

## 判断順

1. まずpwdを確認し、repo作業の場所が `~/Developer/personal` または `~/Developer/work/codia` などの配置ルールに合っているか確認する。
2. cwdが `~/Documents`, `~/Desktop`, `~/Downloads` 配下なら、そのまま続けず正しい場所へ移すか確認する。
3. いまGit repo内で作業しているか確認する。
4. 作るものがそのrepoに属するか確認する。
5. 属するならrepo内の既存構造を読む。
6. 属さないなら `~/AI/outputs`、`~/AI/shared`、`~/AI/archive`、`~/Downloads/_inbox` のどれかに分ける。
7. 意味のあるファイル変更ならREADMEやdocs更新が必要か確認する。
8. commit候補なら機密ファイルチェックを通す。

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

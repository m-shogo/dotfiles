# JS/TS repo template

新規個人JS/TS repoで、必要な時だけコピーして使う安全寄りテンプレートです。

## 目的

- pnpm-firstにする
- lockfileを守る
- CIで最小権限を使う
- Dependabot更新を少し冷ます
- 不便なグローバル強制を避ける

## 使い方

repo rootで必要なファイルだけコピーします。

```bash
cp ~/AI/shared/templates/js-ts-repo/pnpm-workspace.yaml ./pnpm-workspace.yaml
mkdir -p .github/workflows
cp ~/AI/shared/templates/js-ts-repo/.github/workflows/ci.yml ./.github/workflows/ci.yml
cp ~/AI/shared/templates/js-ts-repo/.github/dependabot.yml ./.github/dependabot.yml
```

## 方針

- 既存repoには勝手に適用しない。
- `package-lock.json` や `yarn.lock` があるrepoには、先に確認してから使う。
- 重要repoではthird-party actionsのSHA pinを検討する。
- work配下では明示された時だけ使う。

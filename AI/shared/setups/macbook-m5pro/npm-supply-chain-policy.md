# npm supply chain policy

このMacでのnpmサプライチェーン攻撃対策メモです。

## 現在の方針

```ini
# ~/.npmrc
min-release-age=7
```

`ignore-scripts=true` はグローバルでは有効化しません。

## 理由

- `min-release-age=7` は公開直後の悪意あるpackageを踏みにくくする。
- npm v11.14.1で利用可能。
- `ignore-scripts=true` は安全性が高い一方で、`sharp`, `esbuild`, `playwright`, `puppeteer`, `bcrypt` などで不便になる可能性があるため保留。

## 運用

- 新規個人JS/TS repoはpnpm-first。
- 既存repoはlockfileに従う。
- npmは禁止しない。
- `npx`, `pnpm dlx`, `bunx`, `curl | bash` は確認対象。
- 新規個人repoでCI/Dependabotが必要なら `~/AI/shared/templates/js-ts-repo` を使う。
- CIではfrozen lockfile installを基本にする。
- `.npmrc` はtokenやprivate registry認証が入りやすいので、dotfilesに入れる時は中身を確認する。

## 確認コマンド

```bash
npm config get min-release-age
npm config get ignore-scripts
```

期待値:

```text
7
false
```

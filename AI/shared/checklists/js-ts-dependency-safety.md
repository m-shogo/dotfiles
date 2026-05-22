# JS/TS依存管理チェックリスト

Node.js、npm、pnpm、Yarn、Bunを使うrepoで依存関係を触る前に確認します。

## Package manager

```text
pnpm-lock.yaml がある
→ pnpmを使う。

package-lock.json がある
→ npmを使う。

yarn.lock がある
→ Yarnを使う。

bun.lock / bun.lockb がある
→ Bunを使う。

新規の個人JS/TS repo
→ pnpmを優先し、pnpm-lock.yamlをcommitする。
```

npmは禁止しません。既存repoのpackage managerを勝手に変えません。

## 危険度が高い実行

以下はdownloaded code executionとして扱い、原則確認してから実行します。

```text
npx <package>
pnpm dlx <package>
bunx <package>
curl ... | bash
bash <(curl ...)
remote install scripts
```

## Lockfile

- lockfileを削除しない。
- lockfileを広く再生成しない。
- package manager変更は先に確認する。
- CIやREADMEが指定するpackage managerを優先する。

## npm safety

- `min-release-age=7` を維持する。
- `ignore-scripts=true` はグローバルでは有効化しない。必要ならユーザーに確認する。
- `.npmrc` はtokenやprivate registry認証が入りやすいので、共有前に必ず確認する。

## CI safety

- CIでは `pnpm install --frozen-lockfile` または `npm ci` を使う。
- CIで通常の `pnpm install` や `npm install` を使う場合は理由を確認する。
- GitHub Actions workflowには、まず `permissions: contents: read` を置く。必要なjobだけ権限を足す。
- 重要repoではthird-party actionsのSHA pinを検討するが、全repo強制はしない。

## GitHub repo safety

repoごとに必要なら検討します。

- Dependabot cooldown
- secret scanning / push protection
- GitHub Actions `permissions` の最小化
- third-party actionsのpin

`~/Developer/work/` 配下には、明示されない限り自動適用しません。

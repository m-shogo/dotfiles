# Templates

再利用できるが、全プロジェクトへ自動適用しないテンプレートを置く場所です。

## Files

- `js-ts-repo/`: 新規個人JS/TS repo向けのpnpm-first、frozen lockfile CI、Dependabot cooldownテンプレート。
- `agent-instructions/`: agent instruction用テンプレート。

## 方針

- 既存repoには勝手にコピーしない。
- work配下には明示された時だけ使う。
- 必要なファイルだけコピーする。
- コピー後はrepoのREADME、CI、lockfile、package managerに合わせて調整する。

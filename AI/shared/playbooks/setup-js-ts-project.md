# JS/TS repo setup playbook

新しい個人JS/TS repoを作る時の基本手順です。

## 方針

- 新規個人repoはpnpm-first。
- npmは禁止しない。
- 既存repoはlockfileとproject rulesを優先する。
- 会社repoでは勝手にpackage managerを変えない。

## 新規個人repo

1. repoを `~/Developer/personal` に作る。
2. テンプレートの `mise.toml` をコピーして確認し、`mise trust` と `mise install` で Node.js と pnpm を入れる。
3. `pnpm-lock.yaml` をcommitする。
4. package追加前に `../checklists/js-ts-dependency-safety.md` を確認する。
5. README にセットアップ、dev、lint、typecheck、build、必要な場合は test を書く。必須環境変数は `.env.example` で説明し、起動時に検証する。
6. GitHub ActionsやDependabotを入れる場合は、`~/AI/shared/templates/js-ts-repo` を必要なファイルだけコピーする。
7. CI では `mise exec -- pnpm install --frozen-lockfile` と、ローカルと同じ検証スクリプトを使う。
8. Dependabot を入れる場合は cooldown を使い、PR 数を絞る。Actions はフル SHA に固定する。
9. 主要導線、スマホ幅、キーボード、対象ブラウザーの確認方法を repo に記録する。

## 既存repo

1. lockfileを見る。
2. README、CI、packageManager fieldを見る。
3. 既存のpackage managerを使う。
4. lockfile削除、package manager変更、広い依存更新は確認してから行う。

## downloaded code execution

`npx`, `pnpm dlx`, `bunx`, `curl | bash` は便利ですが、downloadして即実行する操作です。公式docsに書いてあっても、必要性とsourceを確認してから使います。

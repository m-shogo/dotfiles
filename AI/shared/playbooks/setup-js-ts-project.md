# JS/TS repo setup playbook

新しい個人JS/TS repoを作る時の基本手順です。

## 方針

- 新規個人repoはpnpm-first。
- npmは禁止しない。
- 既存repoはlockfileとproject rulesを優先する。
- 会社repoでは勝手にpackage managerを変えない。

## 新規個人repo

1. repoを `~/Developer/personal` に作る。
2. package managerはpnpmを優先する。
3. `pnpm-lock.yaml` をcommitする。
4. package追加前に `../checklists/js-ts-dependency-safety.md` を確認する。
5. READMEにはinstall / dev / build / testコマンドを書く。
6. GitHub ActionsやDependabotを入れる場合は、`~/AI/shared/templates/js-ts-repo` を必要なファイルだけコピーする。
7. CIでは `pnpm install --frozen-lockfile` を使う。
8. Dependabotを入れる場合はcooldownを使い、PR数を増やしすぎない。

## 既存repo

1. lockfileを見る。
2. README、CI、packageManager fieldを見る。
3. 既存のpackage managerを使う。
4. lockfile削除、package manager変更、広い依存更新は確認してから行う。

## downloaded code execution

`npx`, `pnpm dlx`, `bunx`, `curl | bash` は便利ですが、downloadして即実行する操作です。公式docsに書いてあっても、必要性とsourceを確認してから使います。

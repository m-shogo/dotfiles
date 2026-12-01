# 個人向け JS/TS リポジトリテンプレート

新規個人 repo のローカルと CI で同じ Node.js・pnpm を使います。会社や既存 repo では、その repo のバージョン指定・lockfile・運用ルールを優先します。

## 初回セットアップ

適用済みの `~/AI/shared/templates/js-ts-repo/` から必要なファイルを、新規 repo のルートにコピーします。

- `mise.toml` と `pnpm-workspace.yaml` は開発環境と pnpm の設定です。
- AI に作業を頼む repo では `AGENTS.md` と `CLAUDE.md` をセットでコピーします。プロジェクト固有の指示は `AGENTS.md` を編集し、Claude Code は同じ内容を読み込みます。
- `.gitignore` と `.env.example` は実際に使う環境変数や生成物に合わせます。
- `.github/workflows/ci.yml` と `.github/dependabot.yml` は GitHub を使う場合にコピーします。
- `package.json` に `dev`、`lint`、`typecheck`、`build` を定義します。テストがある場合は `test` も定義します。必要なツールは `devDependencies` に入れます。

```bash
mise trust
mise install
mise exec -- pnpm install
mise exec -- pnpm run dev
```

生成した `pnpm-lock.yaml` をコミットします。2回目以降の再現確認と CI は `mise exec -- pnpm install --frozen-lockfile` を使います。Node と pnpm を更新するときは `mise.toml` を更新し、lockfile と CI を一緒に検証します。

## エディタ

`.editorconfig` と `.vscode/` を必要に応じてコピーします。VS Code と Cursor で対象リポジトリのルートを開き、TypeScript を使う場合はワークスペースの TypeScript バージョンを選びます。リンターやフォーマッターの拡張は、その repo が実際に使うものだけを推奨します。

設定後はエディタを起動し直し、統合ターミナルで `mise which node`、`node --version`、`pnpm --version` を確認します。エディタや AI のタスクで PATH が異なる場合は、repo のルートから `mise exec -- pnpm <コマンド>` を使います。

## 開発の入口

- README にセットアップ、開発サーバー、検証、ビルドのコマンドを書きます。ローカルと CI で同じスクリプトを使い、AI にも README を入口として案内します。
- `.env.example` には変数の用途と安全なサンプル値を書きます。必須変数は起動時に検証し、実値は端末またはデプロイ先で管理します。
- 依存ライブラリのビルドスクリプトが必要な場合は内容を確認し、`pnpm-workspace.yaml` で必要なものだけ許可します。
- CI の `lint`、`typecheck`、`build` は必須です。テストを入れた repo では、`test` からも `--if-present` を外します。

## 画面品質

- フォーム、ログイン、購入など、壊れると困る導線から Playwright で検証します。テストに本番の認証情報や実データを使う必要がないよう、テスト環境とデータを用意します。
- スマホ幅とデスクトップ幅、キーボード操作、フォーカスの見え方、フォームのラベルとエラーを確認します。自動検査に加えて主要な操作を人でも確認します。
- Safari が対象なら Playwright の WebKit を検証対象に加え、重要な画面は実際の Safari でも確認します。対象ブラウザー、UI の構成、テスト範囲は repo の README に記録します。

## 実行例と案件別の設定

- [Playwright・アクセシビリティ・画面比較・Lighthouse の実行例](./browser-example/README.md)
- [Docker・Storybook・MSW・実機確認・会社の AI 設定・デプロイ認証](./optional/README.md)

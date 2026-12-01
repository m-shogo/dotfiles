# 案件に応じて追加する構成

## Docker Compose と Dev Container

- WordPress の例は `compose.wordpress.example.yml` にあります。開発用の `DEV_DB_PASSWORD` をローカルの環境で設定し、`docker compose -f compose.wordpress.example.yml config --quiet` で検証してから起動します。phpMyAdmin は `--profile tools` を指定したときだけ起動します。IP はループバックに限定しています。既存 repo の Compose、実行基盤、データ保存先がある場合は repo の指定が優先です。[Docker Compose profiles](https://docs.docker.com/compose/how-tos/profiles/)
- Linux 固有の依存がある JS/TS 案件では、`.devcontainer/devcontainer.json` を repo へコピーできます。この例は Node 24 の開発用イメージです。チームで Node や pnpm のパッチまで揃える場合は、コンテナ内にも mise を用意し、repo の `mise.toml` で導入します。Apple Silicon と CI の両方で使うイメージの対応を確認します。[Dev Container 仕様](https://containers.dev/overview)

## UI、モック、実機

- 共有コンポーネントが増えたら、Storybook の story で通常・読み込み・空・エラーを固定データで再現します。実アプリの主要導線は Playwright、コンポーネント単位の状態は story で見ると、どこで失敗したか追いやすくなります。[Storybook のテスト](https://storybook.js.org/docs/writing-tests)
- モックがブラウザテストだけなら、同梱例の `page.route` で始められます。開発サーバー、コンポーネントテスト、Storybook の間で同じ HTTP モックを共有する必要が出たら、MSW のハンドラーを repo に置きます。[MSW](https://github.com/mswjs/msw)
- Safari 対象の案件では WebKit テストに加えて iPhone 実機か Xcode のシミュレータで主要操作を確認します。シミュレータを使う場合は Xcode の初回ライセンス画面と必要な iOS ランタイムを先に確認します。iPhone の Safari 設定で Web Inspector を有効にし、Mac 側の Safari の開発メニューから対象ページを調べます。[Apple の手順](https://developer.apple.com/documentation/safari-developer-tools/inspecting-ios)

## エディタと会社の AI 設定

- 会社 repo の拡張、Workspace Trust、AI の利用ルールを確認します。Cursor の Privacy Mode を使う場合も、コードの処理先や契約が会社の要件に合うかを会社の方針で判断します。会社 repo の設定とクラウド連携は案件の担当者と確認します。[VS Code Workspace Trust](https://code.visualstudio.com/docs/editing/workspaces/workspace-trust) · [Cursor のデータ利用](https://cursor.com/data-use)

## デプロイ認証

- クラウドが OIDC に対応する案件では、デプロイ専用ジョブに `permissions: { contents: read, id-token: write }` を設定します。クラウド側の信頼ポリシーは repo、ブランチまたは GitHub Environment、対象サービスに限定します。デプロイ先を決めてから、クラウドの公式ログイン Action の SHA を固定し、最小権限で疎通を確認します。[GitHub Actions の OIDC](https://docs.github.com/en/actions/concepts/security/openid-connect)

`contact.handlers.example.mjs` は成功・失敗を固定データで返す MSW ハンドラー例です。MSW を使う repo のテスト用ディレクトリにコピーし、Storybook では対象 story の `parameters.msw.handlers` に渡します。画面に合わせて成功・失敗・読み込み中の各 story を作成します。

# Developer

このディレクトリは、実際のソースコードとGitリポジトリを置く場所です。

## 基本構造

```text
~/Developer
├── personal
├── work
├── learning
├── experiments
└── _archive
```

## 使い分け

```text
personal
→ 個人開発、本番化する可能性がある自分のrepo。

work
→ 会社・クライアント関連のrepo。AIが勝手に共通READMEやdotfiles運用を適用しない。

learning
→ 学習用の写経、チュートリアル、検証コード。

experiments
→ 技術検証や短期の実験。

_archive
→ もう active ではないが残すrepo。
```

## ルール

- 実コードのGit repoは `~/Developer` 配下に置く。
- `~/Documents` にsource repoを作らない。
- repoに属する生成物は、そのrepo内の既存構造に合わせて置く。
- 所属未定・一時的・横断的な生成物だけ `~/AI/outputs` を使う。
- `work` 配下は会社・クライアント領域として扱い、明示なしに共通運用を変更しない。

## 個人と会社の Git 設定

- 個人リポジトリは `~/Developer/personal/` に置きます。Git の `includeIf "gitdir:~/Developer/personal/"` で個人用の設定を読み込みます。chezmoi のリポジトリも `~/Developer/personal/dotfiles/` に置くため、この設定が適用されます。
- 会社ごとに `~/Developer/work/<会社名>/` を用意します。会社ごとの `includeIf` でコミット名義を読み込みます。Git の `user.useConfigOnly=true` を設定し、名義の推測を防ぎます。
- 認証は会社の指定に従います。SSH を使う場合は会社・アカウントごとの鍵とホスト別名を使い、`IdentitiesOnly yes` を指定します。HTTPS 指定の場合は、対象ホスト・アカウントに限定して認証を設定します。コミット名義と GitHub の認証はそれぞれ確認します。
- 会社を追加するときに確認する情報は、社名の短縮名、Git ホスト、会社アカウント、コミット用の表示名とメール、会社指定の認証方式です。会社の設定、鍵、認証情報は各端末のローカルに保存します。
- 最初のコミットや push の前に `repo-check` を実行します。Git が使う名義と `origin` の push 先を読み取り専用で確認します。個人は `m-shogo`、Codia は `CODIA-Corp` が照合対象です。別会社のプロファイルには Git 設定の `repoCheck.remotePrefix` を追加します。

## GitHub からの clone

- `~/.local/bin/repo-clone <URL>` で既知の GitHub 所有者から配置先を選びます。
- `--dry-run` で配置先を確認できます。未知の所有者は `--personal` または `--work <会社名>` を指定します。
- Codia は会社アカウントの認証を使うため、`https://github.com/CODIA-Corp/...` の URL を渡します。新しい会社の Git 認証と名義は別途設定します。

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

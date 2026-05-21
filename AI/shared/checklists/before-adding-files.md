# ファイルを作る前のチェックリスト

新しいファイルやディレクトリを作る前に、短く確認します。

## 0. 作業場所

```text
repoを作る・cloneする・initする・編集する？
→ まずpwdを確認する。

個人repo？
→ ~/Developer/personal

Codia repo？
→ ~/Developer/work/codia

pwdが ~/Documents, ~/Desktop, ~/Downloads 配下？
→ そのまま続けない。正しい場所へ移すか、先に確認する。

書き込み可能なcwd？
→ 正しい配置の承認ではない。
```

## 1. 所属先

```text
このrepoの成果物？
→ repo内の既存構造へ。

一時的・横断的・所属未定？
→ ~/AI/outputs または ~/Downloads/_inbox へ。

再利用できる知識や手順？
→ ~/AI/shared/playbooks または ~/AI/shared/checklists へ。

判断や運用理由？
→ ~/AI/shared/learning/decisions.md へ。
```

## 2. commitしてよいか

- client dataではないか
- private画像やPDFではないか
- `.env`、token、cookie、credentialではないか
- FTP/FFFTP exportではないか
- database dumpではないか
- 生成物をdotfilesへ入れようとしていないか

## 3. docs更新

- 意味のあるファイル追加・削除・移動ならREADME更新を確認する。
- work配下はユーザーが明示した時だけ共通運用を適用する。
- 個人・dotfiles・AI管理repoはREADMEとcommit messageを日本語基本にする。

迷ったら作らず、先に確認します。

# Git の個人・会社アカウントを復元する

個人 repo は `~/Developer/personal/`、会社 repo は `~/Developer/work/<会社名>/` に置きます。設定例の表示名・メール・所有者は、対象アカウントと既存コミットを確認してから置き換えます。会社の具体的な設定と認証情報は端末ローカルに保存します。

## アカウントとプロファイルを用意する

1. GitHub の HTTPS 認証なら `gh auth login --hostname github.com --git-protocol https --web` で必要なアカウントをそれぞれ登録します。会社指定の SSH や SSO がある場合は、その手順で認証します。
2. `mkdir -p ~/.config/git` を実行し、個人は `personal.inc`、会社は `<会社名>.inc` を作ります。既存設定がある場合は該当セクションだけを見直します。
3. 以下の設定例のように、名義と HTTPS の認証をプロファイルに書きます。個人の認証セクションは `https://github.com`、会社は `https://github.com/組織名` にします。GitHub の既定アカウントを変えても各プロファイルの Git HTTPS 認証はアカウント名で選びます。

```gitconfig
[user]
    name = COMMIT_NAME
    email = COMMIT_EMAIL
[credential]
    helper =
[credential "https://github.com/GITHUB_OWNER"]
    username = GITHUB_LOGIN
    useHttpPath = true
    helper = "!f() { test \"$1\" = get || return 0; token=\"$(/opt/homebrew/bin/gh auth token --hostname github.com --user GITHUB_LOGIN)\" || return; printf \"username=GITHUB_LOGIN\\npassword=%s\\n\" \"$token\"; }; f"
```

プロファイル名と会社フォルダ名を一致させます。個人用と会社用のプロファイルを作ったら `~/.gitconfig` に必要な条件付き読み込みを追加します。

```gitconfig
[user]
    useConfigOnly = true
[includeIf "gitdir:~/Developer/personal/"]
    path = ~/.config/git/personal.inc
[includeIf "gitdir:~/Developer/work/COMPANY/"]
    path = ~/.config/git/COMPANY.inc
```

## 誤アカウントを防ぐ確認

- `gh auth status` で両アカウントを確認し、`gh auth switch --hostname github.com --user PERSONAL_LOGIN` で CLI の通常利用を個人に戻します。
- 各 repo で `git var GIT_AUTHOR_IDENT` と `git remote get-url origin` を確認します。会社 repo は会社指定の組織・ホストに向けます。SourceTree を使う場合も、最初の書き込み前に実際の名義とリモートを確認します。
- `GIT_TERMINAL_PROMPT=0 git ls-remote --exit-code origin HEAD` で読み取りを確認します。会社側ではアクセス制限のある repo を使うと、組織にアクセスできることも確認できます。
- 未設定の会社フォルダでは、Git が個人名義を推測せずエラーになることを確認します。新しい会社はプロファイルとフォルダを追加してから作業を始めます。

# Checklists

作業前後に短く確認するためのチェックリストです。

## Files

- `before-adding-files.md`: 新しいファイルやディレクトリを作る前の置き場所・機密・README確認。
- `sensitive-files.md`: commit、共有、要約、アップロード前の機密ファイル確認。
- `js-ts-dependency-safety.md`: npm/pnpmなどJS/TS依存管理前のpackage manager・lockfile・実行安全確認。
- `safe-to-commit.md`: dotfilesや共有repoへ入れてよいもの、入れないものの確認。
- `dotfiles-before-push.md`: `m-shogo/dotfiles` をpushする前の確認。

## 使い方

- 迷ったら、作る前に `before-adding-files.md` を見る。
- commit前は `safe-to-commit.md` を見る。
- dotfiles push前は `dotfiles-before-push.md` を見る。
- 機密が少しでもありそうなら `sensitive-files.md` を見る。

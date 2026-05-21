#!/usr/bin/env bash
set -euo pipefail

repo_root="$(git rev-parse --show-toplevel)"
readme="$repo_root/README.md"

cd "$repo_root"

python3 - "$readme" <<'PY'
import pathlib
import sys

readme = pathlib.Path(sys.argv[1])
root = readme.parent
start = "<!-- managed-files:start -->"
end = "<!-- managed-files:end -->"

excluded_dirs = {".git"}
excluded_files = {
    "README.md",
    ".chezmoiignore",
    ".gitignore",
    ".gitleaks.toml",
    "scripts/update-readme-managed-files.sh",
}

files = []
for path in sorted(root.rglob("*")):
    rel = path.relative_to(root).as_posix()
    parts = set(path.relative_to(root).parts)
    if path.is_dir():
        continue
    if parts & excluded_dirs:
        continue
    if rel in excluded_files:
        continue
    files.append(rel)

lines = [
    start,
    "",
    "以下は `scripts/update-readme-managed-files.sh` で自動更新されます。",
    "",
    "```text",
]
for rel in files:
    lines.append(rel)
lines.append("```")
lines.append(end)
new_block = "\n".join(lines)

text = readme.read_text()
if start in text and end in text:
    before, rest = text.split(start, 1)
    _, after = rest.split(end, 1)
    text = before.rstrip() + "\n\n" + new_block + "\n\n" + after.lstrip("\n")
else:
    anchor = "## AIメモの使い分け"
    section = "## 管理対象ファイル一覧\n\n" + new_block + "\n\n"
    if anchor in text:
        text = text.replace(anchor, section + anchor, 1)
    else:
        text = text.rstrip() + "\n\n" + section

readme.write_text(text)
PY

#!/usr/bin/env bash
set -euo pipefail

repo_root="$(git rev-parse --show-toplevel)"
readme="$repo_root/README.md"

cd "$repo_root"

python3 - "$readme" "${1:-}" <<'PY'
import pathlib
import subprocess
import sys

readme = pathlib.Path(sys.argv[1])
root = readme.parent
start = "<!-- managed-files:start -->"
end = "<!-- managed-files:end -->"

excluded_dirs = {".git", ".github", "scripts"}
excluded_files = {
    "README.md",
    ".chezmoiignore",
    ".gitignore",
    ".gitleaks.toml",
    "scripts/update-readme-managed-files.sh",
}

paths = subprocess.check_output(
    ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
    cwd=root,
).decode().split("\0")
files = [
    rel for rel in sorted(set(paths))
    if rel and (root / rel).is_file()
    and not excluded_dirs.intersection(pathlib.PurePosixPath(rel).parts)
    and rel not in excluded_files
]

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

original = readme.read_text()
text = original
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

mode = sys.argv[2]
if mode == "--check":
    if text != original:
        sys.exit("README の管理対象一覧が古くなっています。scripts/update-readme-managed-files.sh を実行してください。")
elif not mode:
    if text != original:
        readme.write_text(text)
else:
    sys.exit("Usage: scripts/update-readme-managed-files.sh [--check]")
PY

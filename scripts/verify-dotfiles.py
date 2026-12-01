"""Restore into an isolated home and verify the files required for onboarding."""

import os
from pathlib import Path
import stat
import subprocess
import tempfile


def run(*args, **kwargs):
    return subprocess.run(args, check=True, **kwargs)


root = Path(__file__).resolve().parent.parent
run("bash", str(root / "scripts/update-readme-managed-files.sh"), "--check", cwd=root)
with tempfile.TemporaryDirectory(prefix="dotfiles-verify-") as temporary:
    workspace = Path(temporary).resolve()
    home = workspace / "home"
    home.mkdir()
    config = workspace / "chezmoi.toml"
    config.touch()
    chezmoi = (
        "chezmoi", "--source", str(root), "--destination", str(home),
        "--config", str(config), "--persistent-state", str(workspace / "state.db"),
    )

    for _ in range(2):
        run(*chezmoi, "apply", "--exclude", "scripts")
        run(*chezmoi, "verify")

    rules = (home / "AI/shared/ai-instructions/global-agent-rules.md").read_text()
    for relative in (".codex/AGENTS.md", ".claude/CLAUDE.md"):
        assert (home / relative).read_text().split("\n", 5)[5] == rules, relative

    assert stat.S_IMODE((home / ".claude").stat().st_mode) == 0o700
    assert stat.S_IMODE((home / ".npmrc").stat().st_mode) == 0o600
    assert not (home / "scripts").exists()
    assert not (home / ".git").exists()

    for relative in (".zprofile", ".zshrc"):
        assert str(Path.home()) not in (home / relative).read_text()
        run("zsh", "-n", str(home / relative))

    for relative in (".local/bin/brew-install", ".local/bin/repo-clone", ".local/bin/brew-check"):
        command = home / relative
        assert os.access(command, os.X_OK), relative
        run("bash", "-n", str(command))

    for repository, expected in (
        ("m-shogo/dotfiles", "Developer/personal/dotfiles"),
        ("CODIA-Corp/example", "Developer/work/codia/example"),
    ):
        result = run(
            str(home / ".local/bin/repo-clone"), "--dry-run", repository,
            env=dict(os.environ, HOME=str(home)), text=True, capture_output=True,
        )
        assert result.stdout.strip() == str(home / expected)

print("dotfiles: restore, repeat apply, templates, permissions and clone routing passed")

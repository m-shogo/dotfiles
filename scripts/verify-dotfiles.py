"""Restore into an isolated home and verify the files required for onboarding."""

import json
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

    template = home / "AI/shared/templates/js-ts-repo"
    assert (template / ".editorconfig").read_text().startswith("root = true")
    assert json.loads((template / ".vscode/extensions.json").read_text())["recommendations"]
    assert json.loads((template / "optional/.devcontainer/devcontainer.json").read_text())["image"]
    assert os.access(home / ".local/bin/repo-check", os.X_OK)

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

    clone = str(home / ".local/bin/repo-clone")
    verify = str(home / ".local/bin/repo-check")
    env = dict(os.environ, HOME=str(home), GIT_TERMINAL_PROMPT="0",
               GIT_CONFIG_GLOBAL=str(home / ".gitconfig"), GIT_CONFIG_NOSYSTEM="1")
    for arguments in (["unknown/project"], ["--personal", "CODIA-Corp/example"]):
        rejected = subprocess.run([clone, *arguments], env=env, capture_output=True)
        assert rejected.returncode != 0

    personal = home / "Developer/personal"
    personal.mkdir(parents=True, exist_ok=True)
    existing = personal / "exists"
    existing.mkdir()
    sentinel = existing / "keep.txt"
    sentinel.write_text("existing files\n")
    rejected = subprocess.run([clone, "m-shogo/exists"], env=env, capture_output=True)
    assert rejected.returncode != 0 and sentinel.read_text() == "existing files\n"

    run("git", "config", "--global", f"url.file://{workspace}/unavailable/.insteadOf",
        "https://github.com/m-shogo/", env=env)
    rejected = subprocess.run([clone, "m-shogo/fetch-error"], env=env, capture_output=True)
    assert rejected.returncode != 0
    assert not (personal / "fetch-error").exists()
    assert not list(personal.glob(".repo-clone*"))

    local_remote = workspace / "clone-ok"
    run("git", "init", "-q", "-b", "main", str(local_remote), env=env)
    (local_remote / "README.md").write_text("offline clone fixture\n")
    run("git", "-C", str(local_remote), "add", "README.md", env=env)
    run("git", "-C", str(local_remote), "-c", "user.name=Test User",
        "-c", "user.email=test@example.invalid", "commit", "-qm", "initial", env=env)
    # Use the full rewritten path so the offline clone stays within the scratch directory.
    run("git", "config", "--global", f"url.file://{local_remote}.insteadOf",
        "https://github.com/m-shogo/clone-ok", env=env)
    run(clone, "m-shogo/clone-ok", env=env, capture_output=True)
    assert (personal / "clone-ok/README.md").read_text() == "offline clone fixture\n"
    assert not list(personal.glob(".repo-clone*"))

    profile = home / ".config/git/personal.inc"
    profile.parent.mkdir(parents=True)
    profile.write_text("[user]\nname = Test User\nemail = test@example.invalid\n")
    run("git", "config", "--global", "includeIf.gitdir:~/Developer/personal/.path",
        str(profile), env=env)
    run("git", "init", "-q", str(existing), env=env)
    # Use SSH for the guard test so Git's offline HTTPS rewrite does not affect it.
    run("git", "-C", str(existing), "remote", "add", "origin",
        "git@github.com:m-shogo/exists.git", env=env)
    run(verify, str(existing), env=env, capture_output=True)
    run("git", "-C", str(existing), "config", "remote.pushDefault", "other", env=env)
    rejected = subprocess.run([verify, str(existing)], env=env, capture_output=True)
    assert rejected.returncode != 0 and b"default push remote differs" in rejected.stderr
    run("git", "-C", str(existing), "config", "--unset", "remote.pushDefault", env=env)
    run("git", "-C", str(existing), "remote", "set-url", "--push", "origin",
        "https://github.com/CODIA-Corp/example.git", env=env)
    rejected = subprocess.run([verify, str(existing)], env=env, capture_output=True)
    assert rejected.returncode != 0 and b"Personal origin" in rejected.stderr

print("dotfiles: restore, repeat apply, permissions, clone and Git guard checks passed")

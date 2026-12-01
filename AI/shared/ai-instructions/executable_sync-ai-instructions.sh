#!/usr/bin/env bash
set -euo pipefail

targets=(
  "$HOME/AI/shared/ai-instructions/global-agent-rules.md"
  "$HOME/.codex/AGENTS.md"
  "$HOME/.claude/CLAUDE.md"
)

case "${1:-}" in
  "") chezmoi apply "${targets[@]}" ;;
  --check) chezmoi verify "${targets[@]}" ;;
  *) printf 'Usage: %s [--check]\n' "${0##*/}" >&2; exit 2 ;;
esac

#!/usr/bin/env bash
# Runs once, when the Codespace is created.
set -e

# The folder that holds the Claude Code sign-in starts out owned by root.
sudo chown -R "$(id -u):$(id -g)" /home/vscode/.claude

# uv manages Python and the packages this app needs.
curl -LsSf https://astral.sh/uv/install.sh | sh
export PATH="$HOME/.local/bin:$PATH"
uv sync

echo "Setup finished. Next: open README.md, then part-1-by-hand.md"

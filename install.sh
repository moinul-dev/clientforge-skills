#!/usr/bin/env bash
# ClientForge installer — copies skills into your agent's skills folder.
# Usage: ./install.sh [claude|codex] [--force]
# Existing skill folders are skipped unless --force is given.
set -euo pipefail

TARGET="${1:-claude}"
FORCE="${2:-}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

case "$TARGET" in
  claude) DEST="$HOME/.claude/skills" ;;
  codex)  DEST="$HOME/.codex/skills" ;;
  *)
    echo "Unknown target: $TARGET (expected 'claude' or 'codex')" >&2
    exit 1
    ;;
esac

mkdir -p "$DEST"
installed=0
skipped=0

for skill in "$SCRIPT_DIR"/skills/*/; do
  name="$(basename "$skill")"
  if [ -e "$DEST/$name" ] && [ "$FORCE" != "--force" ]; then
    echo "skip    $name (already exists in $DEST — use --force to overwrite)"
    skipped=$((skipped + 1))
  else
    rm -rf "$DEST/$name"
    cp -r "$skill" "$DEST/$name"
    echo "install $name"
    installed=$((installed + 1))
  fi
done

echo
echo "Done: $installed installed, $skipped skipped -> $DEST"
echo "Start a new $TARGET session and ask for help with your offer or outreach."

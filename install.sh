#!/usr/bin/env bash
# Install or update the AISDLC pack in a project.
set -euo pipefail

usage="Usage: ./install.sh <project-folder> <claude|cursor|gemini>"
[ $# -eq 2 ] || { echo "$usage" >&2; exit 1; }

pack="$(cd "$(dirname "$0")" && pwd)"
[ -d "$1" ] || { echo "Folder not found: $1" >&2; exit 1; }
project="$(cd "$1" && pwd)"
tool="$2"

case "$tool" in
  claude) settings=.claude/settings.json; example=claude.settings.json ;;
  cursor) settings=.cursor/hooks.json;    example=cursor.hooks.json ;;
  gemini) settings=.gemini/settings.json; example=gemini.settings.json ;;
  *) echo "$usage" >&2; exit 1 ;;
esac

[ "$project" != "$pack" ] || { echo "Choose your project folder, not the pack folder." >&2; exit 1; }
command -v python3 >/dev/null || { echo "python3 is required." >&2; exit 1; }

# Shared files. An existing policies.yaml is never touched.
shared="$project/.aisdlc"
mkdir -p "$shared/hooks" "$shared/config" "$shared/connectors" "$shared/artifacts/templates"
cp "$pack/AGENTS.md" "$pack/CONVENTIONS.md" "$shared/"
cp "$pack/hooks/"*.py "$pack/hooks/"*.json "$pack/hooks/README.md" "$shared/hooks/"
cp "$pack/config/"*.example.yaml "$shared/config/"
cp "$pack/connectors/README.md" "$shared/connectors/"
cp "$pack/artifacts/templates/"*.md "$shared/artifacts/templates/"

# Skills
mkdir -p "$project/.$tool/skills"
cp -R "$pack/skills/"sdlc-* "$project/.$tool/skills/"

# Keep attachments out of git
ignore='artifacts/tasks/**/attachments/*'
if ! grep -qxF "$ignore" "$project/.gitignore" 2>/dev/null; then
  printf '\n# AISDLC\n%s\n' "$ignore" >> "$project/.gitignore"
fi

echo "Installed AISDLC for $tool in $project"

# Hook
if [ ! -e "$project/$settings" ]; then
  cp "$pack/hooks/$example" "$project/$settings"
elif ! grep -q investigate_guard.py "$project/$settings"; then
  echo
  echo "ACTION NEEDED: $settings already exists, so the read-only hook is NOT active yet."
  echo "Merge in the \"hooks\" section from .aisdlc/hooks/$example"
fi

echo
echo "Next: restart $tool, open the project and say: Run sdlc-orchestrator for <ticket link>"

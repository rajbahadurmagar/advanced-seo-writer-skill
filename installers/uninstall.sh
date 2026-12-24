#!/usr/bin/env bash
# Uninstall the advanced-seo-writer Agent Skill cleanly on Linux / macOS.
set -euo pipefail

TARGET="all"
PROJECT_DIR=""
DRY_RUN=0
NO_BACKUP=0

while [[ $# -gt 0 ]]; do
  case "$1" in
    --target) TARGET="$2"; shift 2 ;;
    --project-dir) PROJECT_DIR="$2"; shift 2 ;;
    --dry-run) DRY_RUN=1; shift ;;
    --no-backup) NO_BACKUP=1; shift ;;
    -h|--help)
      echo "Usage: uninstall.sh [--target all|antigravity|claude|codex|cursor|copilot|agents] [--project-dir DIR] [--no-backup] [--dry-run]"
      exit 0 ;;
    *) echo "Unknown argument: $1" >&2; exit 1 ;;
  esac
done

SKILL_NAME="advanced-seo-writer"
TIMESTAMP="$(date +%Y%m%d-%H%M%S)"
BACKUP_ROOT="$HOME/.skill-backups/uninstall-${SKILL_NAME}-${TIMESTAMP}"

remove_one() {
  local label="$1"
  local dest="$2"
  [[ -d "$dest" ]] || return 0
  if [[ "$DRY_RUN" -eq 1 ]]; then
    echo "[DRY_RUN] would remove $label ($dest)"
    return 0
  fi
  if [[ "$NO_BACKUP" -eq 0 ]]; then
    local safe="${label//[^a-zA-Z0-9_-]/_}"
    mkdir -p "${BACKUP_ROOT}/${safe}"
    cp -R "$dest" "${BACKUP_ROOT}/${safe}/${SKILL_NAME}"
  fi
  rm -rf "$dest"
  echo "[REMOVED] $label ($dest)"
}

if [[ -n "$PROJECT_DIR" ]]; then
  ws="$(cd "$PROJECT_DIR" && pwd)"
  [[ "$TARGET" == "all" || "$TARGET" == "agents" || "$TARGET" == "antigravity" || "$TARGET" == "codex" ]] && remove_one "workspace:agents" "$ws/.agents/skills/$SKILL_NAME"
  [[ "$TARGET" == "all" || "$TARGET" == "claude" ]] && remove_one "workspace:claude" "$ws/.claude/skills/$SKILL_NAME"
  [[ "$TARGET" == "all" || "$TARGET" == "cursor" ]] && remove_one "workspace:cursor" "$ws/.cursor/skills/$SKILL_NAME"
  [[ "$TARGET" == "all" || "$TARGET" == "copilot" ]] && remove_one "workspace:copilot" "$ws/.github/skills/$SKILL_NAME"
else
  [[ "$TARGET" == "all" || "$TARGET" == "antigravity" ]] && remove_one "Antigravity (config)" "$HOME/.gemini/config/skills/$SKILL_NAME"
  [[ "$TARGET" == "all" || "$TARGET" == "antigravity" ]] && remove_one "Antigravity (global)" "$HOME/.gemini/antigravity/skills/$SKILL_NAME"
  [[ "$TARGET" == "all" || "$TARGET" == "agents" ]] && remove_one "Universal (.agents)" "$HOME/.agents/skills/$SKILL_NAME"
  [[ "$TARGET" == "all" || "$TARGET" == "claude" ]] && remove_one "Claude Code" "$HOME/.claude/skills/$SKILL_NAME"
  [[ "$TARGET" == "all" || "$TARGET" == "codex" ]] && remove_one "OpenAI Codex" "$HOME/.codex/skills/$SKILL_NAME"
  [[ "$TARGET" == "all" || "$TARGET" == "cursor" ]] && remove_one "Cursor" "$HOME/.cursor/skills/$SKILL_NAME"
  [[ "$TARGET" == "all" || "$TARGET" == "copilot" ]] && remove_one "GitHub Copilot" "$HOME/.copilot/skills/$SKILL_NAME"
fi
echo "Done."

#!/usr/bin/env bash
# Install or upgrade the advanced-seo-writer Agent Skill on Linux / macOS.
set -euo pipefail

TARGET="all"
PROJECT_DIR=""
DRY_RUN=0

while [[ $# -gt 0 ]]; do
  case "$1" in
    --target) TARGET="$2"; shift 2 ;;
    --project-dir) PROJECT_DIR="$2"; shift 2 ;;
    --dry-run) DRY_RUN=1; shift ;;
    -h|--help)
      echo "Usage: install.sh [--target all|antigravity|claude|codex|cursor|copilot|agents] [--project-dir DIR] [--dry-run]"
      exit 0 ;;
    *) echo "Unknown argument: $1" >&2; exit 1 ;;
  esac
done

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
SOURCE_SKILL="$REPO_ROOT/skills/advanced-seo-writer"
SKILL_NAME="advanced-seo-writer"
TIMESTAMP="$(date +%Y%m%d-%H%M%S)"
BACKUP_ROOT="$HOME/.skill-backups/${SKILL_NAME}-${TIMESTAMP}"

if [[ ! -d "$SOURCE_SKILL" ]]; then
  echo "ERROR: Source skill not found: $SOURCE_SKILL" >&2
  exit 1
fi

install_one() {
  local label="$1"
  local root="$2"
  local dest="${root}/${SKILL_NAME}"
  if [[ "$DRY_RUN" -eq 1 ]]; then
    echo "[DRY_RUN] $label -> $dest"
    return 0
  fi
  mkdir -p "$root"
  if [[ -d "$dest" ]]; then
    local safe="${label//[^a-zA-Z0-9_-]/_}"
    mkdir -p "${BACKUP_ROOT}/${safe}"
    cp -R "$dest" "${BACKUP_ROOT}/${safe}/${SKILL_NAME}"
    rm -rf "$dest"
    echo "[UPGRADED] $label -> $dest (backed up)"
  else
    echo "[INSTALLED] $label -> $dest"
  fi
  cp -R "$SOURCE_SKILL" "$dest"
  if command -v python3 >/dev/null 2>&1; then
    python3 "$SOURCE_SKILL/scripts/validate_skill.py" --skill-dir "$dest" >/dev/null && echo "  Validation: PASS" || { echo "  Validation: FAIL" >&2; exit 1; }
  fi
}

if [[ -n "$PROJECT_DIR" ]]; then
  ws="$(cd "$PROJECT_DIR" && pwd)"
  [[ "$TARGET" == "all" || "$TARGET" == "agents" || "$TARGET" == "antigravity" || "$TARGET" == "codex" ]] && install_one "workspace:agents" "$ws/.agents/skills"
  [[ "$TARGET" == "all" || "$TARGET" == "claude" ]] && install_one "workspace:claude" "$ws/.claude/skills"
  [[ "$TARGET" == "all" || "$TARGET" == "cursor" ]] && install_one "workspace:cursor" "$ws/.cursor/skills"
  [[ "$TARGET" == "all" || "$TARGET" == "copilot" ]] && install_one "workspace:copilot" "$ws/.github/skills"
else
  [[ ( "$TARGET" == "all" || "$TARGET" == "antigravity" ) && -d "$HOME/.gemini/config" ]] && install_one "Antigravity (config)" "$HOME/.gemini/config/skills"
  [[ ( "$TARGET" == "all" || "$TARGET" == "antigravity" ) && -d "$HOME/.gemini/antigravity" ]] && install_one "Antigravity (global)" "$HOME/.gemini/antigravity/skills"
  [[ ( "$TARGET" == "all" || "$TARGET" == "agents" ) && -d "$HOME/.agents" ]] && install_one "Universal (.agents)" "$HOME/.agents/skills"
  [[ ( "$TARGET" == "all" || "$TARGET" == "claude" ) && -d "$HOME/.claude" ]] && install_one "Claude Code" "$HOME/.claude/skills"
  [[ ( "$TARGET" == "all" || "$TARGET" == "codex" ) && -d "$HOME/.codex" ]] && install_one "OpenAI Codex" "$HOME/.codex/skills"
  [[ ( "$TARGET" == "all" || "$TARGET" == "cursor" ) && -d "$HOME/.cursor" ]] && install_one "Cursor" "$HOME/.cursor/skills"
  [[ ( "$TARGET" == "all" || "$TARGET" == "copilot" ) && -d "$HOME/.copilot" ]] && install_one "GitHub Copilot" "$HOME/.copilot/skills"
fi
echo "Done."

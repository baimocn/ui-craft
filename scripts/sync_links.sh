#!/usr/bin/env bash
# 墨构 (ui-craft) 全局软链接一键同步脚本
# 兼容环境：Antigravity (~/.gemini/config/skills)、ZCode (~/.zcode/skills)、
#          Claude Code (~/.claude/skills)、Codex / Agents (~/.agents/skills)

set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SKILL_SRC="${REPO_ROOT}/skills/ui-craft"
ARCHIVE_DIR="${UI_CRAFT_ARCHIVE_DIR:-${HOME}/.cache/ui-craft-archived-skills}"
STAMP="$(date +%Y%m%d_%H%M%S)"

if [[ ! -f "${SKILL_SRC}/SKILL.md" ]]; then
  echo "[ERROR] 未找到技能入口文件: ${SKILL_SRC}/SKILL.md" >&2
  exit 1
fi

TARGET_DIRS=(
  "${HOME}/.gemini/config/skills"
  "${HOME}/.zcode/skills"
  "${HOME}/.claude/skills"
  "${HOME}/.agents/skills"
)

echo "=== 1. 挂载全局软链接 ui-craft -> ${SKILL_SRC} ==="
for dir in "${TARGET_DIRS[@]}"; do
  mkdir -p "${dir}"
  link_path="${dir}/ui-craft"
  if [[ -L "${link_path}" ]]; then
    rm -f "${link_path}"
  elif [[ -e "${link_path}" ]]; then
    mkdir -p "${ARCHIVE_DIR}"
    parent_tag="$(basename "$(dirname "${dir}")")"
    dest="${ARCHIVE_DIR}/${parent_tag}_ui-craft_${STAMP}"
    echo "  [archive] 备份已有实体目录: ${link_path} -> ${dest}"
    mv "${link_path}" "${dest}"
  fi
  ln -s "${SKILL_SRC}" "${link_path}"
  echo "  [linked] ${link_path} -> $(readlink "${link_path}")"
done

echo "=== 2. 当前四大全局技能目录状态核验 ==="
for dir in "${TARGET_DIRS[@]}"; do
  echo "--- ${dir} ---"
  ls -la "${dir}/ui-craft"
done

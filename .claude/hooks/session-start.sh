#!/usr/bin/env bash
# SessionStart hook — har yangi sessiyada meta-skill kontekstini in'ektsiya qiladi.
# jq bo'lsa {priority, message} JSON chiqaradi; bo'lmasa yumshoq INFO bilan tushadi.

set -euo pipefail

ROOT="${CLAUDE_PROJECT_DIR:-$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)}"
META_SKILL="$ROOT/.claude/skills/using-agent-skills/SKILL.md"

NOTE="Blog (web) loyihasi. Til: o'zbekcha promptlar. Murakkab ish uchun /feature → orchestrator pipeline. Qoidalar: CLAUDE.md."

if ! command -v jq >/dev/null 2>&1; then
  echo "INFO: jq topilmadi — meta-skill avtomatik yuklanmadi. Qo'lda: /using-agent-skills" >&2
  exit 0
fi

if [ -f "$META_SKILL" ]; then
  SKILL_CONTENT="$(cat "$META_SKILL")"
else
  SKILL_CONTENT="(using-agent-skills/SKILL.md topilmadi)"
fi

MESSAGE=$(printf '%s\n\n---\n\n%s' "$NOTE" "$SKILL_CONTENT")

jq -n --arg msg "$MESSAGE" '{priority: "high", message: $msg}'

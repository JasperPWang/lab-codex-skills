#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
if [[ -z "${VALIDATOR:-}" ]]; then
  VALIDATOR="$HOME/.codex/skills/.system/skill-creator/scripts/quick_validate.py"
  # Fall back only for missing tooling, never for a rejected skill.
  if [[ ! -f "$VALIDATOR" ]] || ! python3 -c 'import yaml' 2>/dev/null; then
    echo "quick_validate or PyYAML unavailable; running basic checks only" >&2
    exec python3 "$SCRIPT_DIR/simple-validate-skills.py" "$SKILL_ROOT"
  fi
fi

# The external validator may accept an empty quoted description.
basic_status=0
python3 "$SCRIPT_DIR/simple-validate-skills.py" "$SKILL_ROOT" || basic_status=$?
count=0
failed=0
for skill_md in "$SKILL_ROOT"/*/SKILL.md; do
  [[ -f "$skill_md" ]] || continue
  skill_dir="${skill_md%/SKILL.md}"
  count=$((count + 1))
  if ! result="$(python3 "$VALIDATOR" "$skill_dir" 2>&1)"; then
    printf '%s: %s\n' "${skill_dir##*/}" "$result" >&2
    failed=$((failed + 1))
  fi
done
printf 'strict checked skills: %d, failed: %d\n' "$count" "$failed"
[[ "$basic_status" -eq 0 && "$count" -gt 0 && "$failed" -eq 0 ]]

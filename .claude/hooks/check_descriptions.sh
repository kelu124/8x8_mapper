#!/usr/bin/env bash
# Stop hook: every sheet folder (outputs/*/, new_outputs/*/) that holds sprite
# data must also hold a description.md. If some are missing, block the stop
# and tell Claude which ones to write. Never blocks twice in a row.
input=$(cat)
[ "$(jq -r '.stop_hook_active // false' <<<"$input")" = "true" ] && exit 0

cd "${CLAUDE_PROJECT_DIR:-$(dirname "$0")/../..}" || exit 0
missing=()
for d in outputs/*/ new_outputs/*/; do
  [ -d "$d" ] || continue
  ls "$d"*_8x8.json >/dev/null 2>&1 || continue      # not a sheet folder
  [ -f "${d}description.md" ] || missing+=("${d%/}")
done
[ ${#missing[@]} -eq 0 ] && exit 0

list=$(printf '%s, ' "${missing[@]}"); list=${list%, }
jq -n --arg r "These sheet folders have no description.md: $list. For each, look at its sheet.png (and the source image named in its JSON) and write <folder>/description.md describing the sheet's content (theme, what the sprites depict, layout, count, palette/style, notable or problematic sprites, source), following the format of existing description.md files. Do not restate that they are 8x8 sprites." \
  '{decision: "block", reason: $r}'

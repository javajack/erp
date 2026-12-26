#!/usr/bin/env bash
# Run a queue of Codex tasks with bounded parallelism.
# usage: run_queue.sh <queue.tsv> <map.tsv> [max_parallel]
#   queue.tsv: label <TAB> prompt_file <TAB> web (1 = live web search allowed, 0 = files only)
#   map.tsv:   label <TAB> task_dir   (appended as tasks start; a label already in the map is skipped)
# Create <queue.tsv>.stop to stop launching new tasks.
set -u
Q="$1"; MAP="$2"; MAXP="${3:-8}"
D="${CODEX_SKILL_DIR:-$HOME/.claude/skills/delegating-to-codex/scripts}"
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"
touch "$MAP"
running() {
  local n=0 l d
  while IFS=$'\t' read -r l d; do
    [ -z "$d" ] && continue
    if grep -qE 'RUNNING|QUEUED' "$d/status" 2>/dev/null; then n=$((n+1)); fi
  done < "$MAP"
  echo "$n"
}
while IFS=$'\t' read -r label pf web <&3; do
  [ -z "$label" ] && continue
  cut -f1 "$MAP" | grep -qxF "$label" && continue
  while [ "$(running)" -ge "$MAXP" ]; do [ -f "$Q.stop" ] && exit 0; sleep 15; done
  [ -f "$Q.stop" ] && exit 0
  extra='-c approval_policy="never"'
  [ "$web" = "1" ] && extra='-c web_search="live" -c approval_policy="never"'
  out=$(CODEX_TIMEOUT="${CODEX_TIMEOUT:-7200}" CODEX_EXTRA="$extra" "$D/codex-bg.sh" write "$ROOT" "$label" "$(cat "$pf")" < /dev/null)
  dir=$(printf '%s\n' "$out" | sed -n 's/^task_dir: //p' | head -1)
  printf '%s\t%s\n' "$label" "$dir" >> "$MAP"
  sleep 3
done 3< "$Q"
echo "queue complete"

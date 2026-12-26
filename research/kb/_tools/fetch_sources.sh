#!/usr/bin/env bash
# Clone every source repository at the exact commit recorded in research/kb/sources.lock.json.
# The clones land in ./sources (ignored by git). Nothing in them is executed by the knowledge-base tools.
set -euo pipefail
root="$(cd "$(dirname "$0")/../../.." && pwd)"
lock="$root/research/kb/sources.lock.json"
mkdir -p "$root/sources"
python3 -I - "$lock" <<'PY' | while IFS=$'\t' read -r name repo commit; do
import json, sys
for s in json.load(open(sys.argv[1])):
    print(s["name"], s["repo"], s["commit"], sep="\t")
PY
  dir="$root/sources/$name"
  if [ -d "$dir/.git" ] && [ "$(git -C "$dir" rev-parse HEAD)" = "$commit" ]; then echo "ok   $name $commit"; continue; fi
  rm -rf "$dir"; mkdir -p "$dir"
  git -C "$dir" init -q
  git -C "$dir" remote add origin "https://github.com/$repo.git"
  git -C "$dir" fetch -q --depth 1 origin "$commit"
  git -C "$dir" checkout -q FETCH_HEAD
  echo "got  $name $commit"
done

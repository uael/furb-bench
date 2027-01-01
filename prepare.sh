#!/bin/bash
# prepare.sh: proves the judge of each task both ways, each in a log of its own, so one that cannot be set up keeps no other waiting. Asks no model. SIDE=1 plays one at a time, and each waits while a round plays, since a loaded Mac costs its harnesses replies.
cd "$(dirname "$0")" || exit; export PATH="$PATH:$HOME/.cache/furb-bench/native.noindex/base/npm/bin"; mkdir -p prepared
one() { while pgrep -f 'bench.py play' > /dev/null; do sleep 20; done; ./bench.py prepare none --tasks "$1" > "prepared/$1.txt" 2>&1; echo "$1: code $?, $(tail -n 1 "prepared/$1.txt" | cut -c1-500)"; }
export -f one
printf '%s\n' "$@" | xargs -P "${SIDE:-3}" -n 1 bash -c 'one "$0"'

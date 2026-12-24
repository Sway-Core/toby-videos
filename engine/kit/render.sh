#!/bin/sh
# usage: render.sh vid...
cd "$(dirname "$0")"; mkdir -p /home/claude/out
for v in "$@"; do
  N=$(OMP_NUM_THREADS=1 python3 kit.py $v count | tail -1 | cut -d' ' -f1)
  seq 0 $((N-1)) | OMP_NUM_THREADS=1 xargs -P2 -I{} python3 kit.py $v shot {}
  python3 kit.py $v mix && echo DONE $v
done

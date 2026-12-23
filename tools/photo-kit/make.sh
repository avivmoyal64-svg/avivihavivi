#!/bin/sh
# sh tools/photo-kit/make.sh <slug> [<slug> ...]      p/<slug>.webp (white background) -> f/<slug>.webp (cut out, same face size as everyone else)
export PYTHONDONTWRITEBYTECODE=1   # no __pycache__ folders in the repo
set -e
K=$(cd "$(dirname "$0")" && pwd); export REPO=${REPO:-$(cd "$K/../.." && pwd)} WORK=${WORK:-/tmp/photo-kit}
sh "$K/setup.sh"
mkdir -p "$WORK/up" "$WORK/mask" "$REPO/f"
"$WORK/v/bin/python" "$K/upscale.py" "$@"
"$WORK/v/bin/python" "$K/matte.py" "$@"
"$WORK/v12/bin/python" "$K/face.py" "$@" 2>/dev/null
"$WORK/v/bin/python" -W ignore "$K/frame.py" "$@"

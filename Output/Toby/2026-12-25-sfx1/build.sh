#!/bin/sh
# Rebuild everything. Needs ffmpeg, python3 with numpy/scipy, playwright (+ Google Chrome).
# Reads (never writes) the px3 worktree (AVEGEE_GAME) and the tf1 worktree (AVEGEE_TF1). Audio goes to Output/Review only.
set -e
cd "$(dirname "$0")"
export SFX1_WORK="${SFX1_WORK:-/tmp/sfx1-work}" PYTHONDONTWRITEBYTECODE=1
python3 fetch_cc0.py
python3 render_current.py
python3 effects.py & a=$!
python3 voices.py th & b=$!
wait $a; wait $b
python3 check.py
python3 sample_battle.py
python3 page.py
python3 browser_check.py

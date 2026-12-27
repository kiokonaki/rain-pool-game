#!/usr/bin/env bash
# Renders every take with Bloodshot, then packs public/sfx.mp3 and public/sfx.json.
# BLOODSHOT_HOST is an ssh host with a Bloodshot checkout (pinned Blood 0.0.23) at ~/projects/bloodshot.
set -euo pipefail; cd "$(dirname "$0")"
H=${BLOODSHOT_HOST:?ssh host with a Bloodshot checkout}; B=projects/bloodshot; K=$B/target/rain_pool_kit
rsync -az rain_pool_sounds.blood "$H:$B/src/examples/flagship/"
ssh -o BatchMode=yes "$H" "mkdir -p $K && cd $B && ./scripts/bloodshot build rain_pool_sounds && ./target/rain_pool_sounds"
rsync -az "$H:$K/" out/
python3 pack.py

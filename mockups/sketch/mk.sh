# mk.sh <srcdir> <out>: the game plus the stage entry, built aside
set -e; d=$(mktemp -d); cp -r $1/game $1/package.blood $d/; cp $(dirname $0)/stage.blood $d/game/; sed -i 's/"set_ghost",/"set_ghost", "stage", "tap_drop",/' $d/package.blood
cd $d; git init -q .; BLOOD_CC=clang-19 BLOOD_WASM_LD=/usr/lib/llvm-19/bin/wasm-ld blood build game.main --target wasm32-unknown-unknown --emit cdylib -o $2 2>&1 | tail -5

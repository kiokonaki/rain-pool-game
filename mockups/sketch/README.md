# Sketch tools

How `mockups/more-procedural-3.html` was made: the real game, built twice, once from `main` and once from the sketches.

- `mk.sh <folder with game/> <out.wasm>`: builds the game with `stage.blood`, which sets up one scene (15 to 40) and one take of it. For `main`, drop the `fish.swim.was` line from `stage.blood`.
- `scenes.js`: how long each scene is, what is in view and where the fish goes.
- `run.mjs sheet <out.png> <scene> [takes]`: a contact sheet, today above sketch. Needs `old.wasm` and `a.wasm` beside it.
- `same.mjs <folder>`: plays the same runs on both builds and compares position, score and sounds on every frame. Expects the builds in `<folder>/t/`.
- `soak.mjs <folder>`: the same over 24 long runs, some with reduced motion, and counts white pixels so no new flash slips in.
- `page.py <folder>`: writes the page. `gif3.mjs` and `gif4.mjs <out.gif>`: the GIFs.

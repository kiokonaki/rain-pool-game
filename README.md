# RAIN POOL — the game

A 1-bit pixel fish dodging raindrops. It opens on the
[rain-pool](https://github.com/diogo7dias/fframes-fun/tree/main/videos/rain-pool) loop (a figure
turning in the rain), zooms into the water, and becomes a top view of the pond: you are the fish.
Each drop warns two ways: its shadow fills from sparse to solid, and a ring shrinks onto the
shadow's edge; it lands, with a soft water plip, when the ring meets the
edge. One hit and you sink. Enemies join as you survive, each with a little cunning (rules, no AI):

- **Hunter**: aims where you're heading, flanks with others, shivers, lunges straight, rests.
- **Puffer**: drifts toward you and puffs into a spiky ball when you come close.
- **Eel**: a long, slow-turning serpent; its whole body is deadly.
- **Piranha school**: six tiny fish that flock and home in ahead of you.

Drops kill enemies too (a school loses one fish at a time), and two different enemies that touch
both die. Score is the time you stayed up; the best 10 go on a shared board with
3-letter initials.

- Steer: mouse (the fish follows), touch (drag anywhere, like a trackpad), or arrows / WASD.
- Phones: tilt to roll the fish like a marble (the way you hold it at the start counts as level;
  a finger on the screen overrides tilt). `TILT ON/OFF` sits top-left on the title and score screens.
- `M` or the speaker icon mutes.

## How it's built

- `game/*.blood` + `package.blood`: the game simulation, intro ray-marcher, enemies, 1-bit Bayer
  dither renderer, and 3x5 pixel font written in [Blood](https://github.com/anomalyco/blood) and
  compiled to `public/game.wasm` (`wasm32-unknown-unknown`, zero host imports).
  - `game/types.blood` & `game/world.blood`: state structs, RNG, mode loop, fish steering, drops, splashes, wakes.
  - `game/enemies.blood`: hunter, puffer, school, and eel behaviors and collisions.
  - `game/intro.blood`: the rain-pool intro loop (ray-marched figure, rain, ripples, stars, zoom).
  - `game/paint.blood` & `game/draw.blood`: 1-bit pixel primitives, Bayer dithering, 3x5 font, all screens.
  - `game/juice.blood`: game feel (near-miss slow motion, hit freeze and iris, jelly fish, crowns, bursts, lightning, big tens). It never moves a hitbox or the score clock.
  - `game/moments.blood`: the arrival, lunge line, eel light, crashes, record, bones and the top 10 raining in. The clock starts when the opening drop lands.
  - `game/thrills.blood`: falling streaks, spray, the edge slap, heartbeat, enemies rising, dizzy hunters and the ghost of your best run (the page records it in localStorage, `rp-ghost`).
  - `game/depths.blood` & `game/eaters.blood`, `game/shells.blood`, `game/life.blood` & `game/acts.blood`: what lives below: the eyes, and the eater that comes up for the dead, with seventeen looks picked at random, each with its own way in and its own way out. They are procedural: a seed per meal and a sense of the fish and the drops make every one different (`game/life.blood`).
  - `game/limbs.blood`, `game/moods.blood`, `game/pack.blood` & `game/grown.blood`: what makes the eaters creatures. Arms, strands and the moray's body have weight, on springs stepped at a fixed rate; five moods; the meal changes them on the way down (puffer, eel, school); one in six meals brings a rival; an eater met before in a run comes back older, bigger and scarred; the little ones are a pack with a leader; and the eleventh eater grows its body from its seed.
  - `game/bodies.blood`: bodies that bend: your fish, the hunter, puffer, school and eel swim on two springs each, stepped with the pond. Everything else that moves (splashes, crashes, bones, lightning beast, title) takes its shape from a seed made from its place, so no two are alike and no dice are added. Looks only.
  - `game/soft.blood` & `game/built.blood`: six eaters with no drawing at all, only rules: a net of threads, drops that melt together, a carpet of cells; a zipper, a face of loose stones, and a strider whose legs find their own footing.
  - `game/tricks.blood`: riding waves, the rewind before a new run, the hunter's jaws, the plume, cut rings, the puffer let go, the last breath.
  - `game/water.blood`: blows the grid up to 675x900 and rolls the pond surface: real waves in dark grey grain that drops and swimmers make, and that bounce off the edge.
  - `game/main.blood`: wasm32 FFI exports (`tick`, `width`, `height`, `state_bytes`, input/board/sfx bridges).
  - `game/world_tests.blood`: unit tests (`blood test`).
- `public/index.html`: thin browser shell loading `public/game.wasm` onto a pixelated canvas,
  playing `public/sfx.mp3` takes for wasm sound events, and talking to `/api/*`.
- `sounds/`: the sound effects, synthesised with [Bloodshot](https://github.com/anomalyco/bloodshot).
  `rain_pool_sounds.blood` holds the recipes; `BLOODSHOT_HOST=user@host sounds/build.sh` renders the
  takes and `pack.py` packs `public/sfx.mp3` and `public/sfx.json` at the old loudness.
- `src/worker.js`: a Cloudflare Worker that serves `public/` and the board API, on Workers KV
  (one key holds the top 10; used run tokens are keys that expire).
  `/api/start` signs a run token (HMAC with `SECRET`); `/api/score` takes initials and a score
  once per token and only if the score is no longer than the real time since the token.

## Work on it

```sh
blood test                                                                                              # Blood unit tests
blood check && blood lint                                                                               # Blood type & lint checks
BLOOD_CC=clang-19 BLOOD_WASM_LD=/usr/lib/llvm-19/bin/wasm-ld \
  blood build game.main --target wasm32-unknown-unknown --emit cdylib -o public/game.wasm               # build wasm
npm install
echo "SECRET=$(openssl rand -hex 32)" > .dev.vars
npm run dev          # worker + local KV on http://localhost:8787
npm test             # score checks
npm run e2e          # smoke test against the dev server
npm run lint:ui      # lintapple
```

## Deploy (Cloudflare)

The KV namespace (`SCORES`) and the `SECRET` already exist on the account. To redeploy:

```sh
npm run deploy
```

From scratch: `npx wrangler kv namespace create SCORES` (put the id in `wrangler.jsonc`), then
`openssl rand -hex 32 | npx wrangler secret put SECRET`, then `npm run deploy`.

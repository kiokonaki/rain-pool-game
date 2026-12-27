import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";

test("swimming makes grey waves that stay bounded, and only deep things are the other greys", async () => {
  const { instance: { exports: e } } = await WebAssembly.instantiate(fs.readFileSync(new URL("public/game.wasm", import.meta.url)), {});
  e.__wasm_call_ctors();
  const st = e.blood_alloc(e.state_bytes(), 16), px = e.blood_alloc(e.width() * e.height() * 4, 16);
  const big = e.blood_alloc(675 * 900 * 4, 16), water = e.blood_alloc(e.water_bytes(), 16);
  new Uint8Array(e.memory.buffer, water, e.water_bytes()).fill(0);
  e.set_env(st, 0, 0, 0, 0, 0x414141, 0);
  const seen = new Map();
  for (let i = 0; i < 2400; i++) { // 40 s: start, swim to and fro, start again after each death
    e.tick(st, px, 16 + (i % 3 === 0), i % 200 === 0 ? 16 : Math.floor(i / 40) % 2 ? 1 : 2, 90, 200);
    e.set_ghost(st, 1, 90 + 60 * Math.sin(i / 50), 120);
    e.compose(st, px, big, water);
    if (i % 60 === 0) for (const v of new Uint32Array(e.memory.buffer, big, 675 * 900)) seen.set(v, (seen.get(v) || 0) + 1);
  }
  const inks = [...seen.keys()].filter((v) => v !== 0xff282828); // the eater, which comes only when something died
  assert.deepEqual(inks.sort((a, b) => a - b), [0xff000000, 0xff444444, 0xff6a6a6a, 0xffffffff]);
  for (const h of new Float32Array(e.memory.buffer, water, 225 * 300)) assert.ok(Math.abs(h) < 30, `wave height ${h}`);
});

import base64,re,sys
S=sys.argv[1]
old=open('mockups/more-procedural-2.html').read()
font=re.search(r"@font-face\{font-family:GM;.*?\}",old).group(0)
b=lambda f:base64.b64encode(open(f'{S}/t/{f}.wasm','rb').read()).decode()
sc=open(f'{S}/t/scenes.js').read()
# number, title, today (F fixed, S shape varies, L live), first?, what now, what then, idea
I=[
(15,"Your fish swims","F",1,"One wag, always the same speed, even when you stop. The body is stiff.","The spine is two springs. Speed drives the tail, a turn bends the body, a stop sends one last kick to the tip.","Opus, Astra"),
(16,"Hard turn and wall slap","F",0,"The same 15 beads in the same fan, every time.","A skin of water tears into beads of all sizes. At a wall it splits in two, and the longer stream runs the way you were going.","Opus, Astra"),
(17,"Small splash","S",1,"Round rings with random gaps. Six drops in a perfect star.","The ring leaves ragged and rounds off. Three to six beads, mostly to one side, each lands on its own.","Opus, Astra"),
(18,"Big splash","S",1,"13 beads, evenly spaced all round.","A wall of water with four to seven peaks. Each peak stretches, thins and lets a bead go. Sometimes a jet answers.","Opus, Astra"),
(19,"Hunter swims","F",1,"Your fish's stiff wag, with hollow skin.","It bends through turns and coils before it strikes. Every hunter has its own tail.","Opus, Astra"),
(20,"Hunter's jaws","F",0,"One set of teeth for all of them.","Each hunter has its own teeth. The lower jaw is loose and springs back after the snap.","Opus, Astra"),
(21,"Dizzy hunter","F",0,"One full turn, three equal stars on one path.","It spins either way and sways. Two to four stars bunch up, spread, and fall off one by one.","Opus, Astra"),
(22,"Puffer","F",1,"Twelve equal spikes. It always lets go with the same spin and five bubbles.","Its skin wobbles. Spikes stand up in a wave from your side. It lets go like a balloon, never the same way.","Opus, Astra"),
(23,"School","F",0,"Six equal fish, all wagging at one speed.","A kick runs from the first fish to the last. Some are longer. Tails swing out in turns.","Astra"),
(24,"Eel's light","F",0,"The body is already live. The light runs down it at one speed.","The light hurries and lingers, now and then there are two, and it pools outside each bend. A frill ripples along the body.","Opus, Astra"),
(25,"Rising from the deep","F",1,"It grows on the spot. Seven bubbles in fixed places.","It winds up on a small curve of its own, rolling, with bubbles off its shoulder. It still surfaces at the same place and moment.","Opus, Astra"),
(26,"An enemy breaks apart","S",1,"A cloud of tiny dots.","It cracks into three to six pieces. They tumble away from the drop that hit it and wear down.","Opus, Astra"),
(27,"Plume after a kill","F",0,"The same straight column and one bead.","The column leans, sways, necks and snaps. One to three small beads break off first.","Opus, Astra"),
(28,"Ring you swim through","F",0,"Two equal curls, two beads.","The torn ends snap back like thread. A grazing cut drags one end into a long hook.","Opus, Astra"),
(29,"Two enemies crash","F",0,"Ten rays, always at the same angles. A perfect ring.","Rays run along the line they met on. The ring starts squeezed and springs round.","Opus, Astra"),
(30,"Lightning beast","F",1,"One beast, two mirrored paths.","Three beasts, never the same one twice in a row: a long back, a ray, a serpent. Each swims, on its own way across.","Opus"),
(31,"Huge eyes","S",0,"They dart live, but blink at fixed moments, in two fixed places.","Four moods: curious, sleepy, cross, lopsided. New place, slant and blinks each time, and they look at big drops.","Opus, Astra"),
(32,"Ten second number","F",0,"It rises as one block. Ripples bend it.","Every block floats up on its own, bumps into place, and sinks in no fixed order. Astra would leave this one alone.","Opus"),
(33,"Old record falls","F",0,"Each digit always falls to the same spot.","Digits come loose in any order and swing down like leaves.","Opus, Astra"),
(34,"You are hit","F",0,"18 even rays. A perfect circle closes. The body turns slowly.","Rays point away from what hit you. The light closes in tongues, like water. The body rocks down like a leaf.","Opus, Astra"),
(35,"Last bubble","F",0,"One path up, one pop into four.","It keeps your last direction, wobbles as it climbs, and bursts into three to six pieces. The tiny fish kicks.","Opus, Astra"),
(36,"Skeleton","F",0,"Stiff. It rocks a little.","A loose chain. The tail follows the current and each wave. One rib is broken off, and now and then the jaw moves.","Opus, Astra"),
(37,"Near miss echoes","F",0,"Copies in a straight line behind you.","Copies where you really were, bent as you were bent. Astra would leave this one alone.","Opus"),
(38,"Light on the water","F",0,"110 single dots that slide right.","Short broken strokes that lie along a slow current. They make way for the fish and for ripples.","Opus, Astra"),
(39,"Title: the figure","F",1,"The same 12 second turn, for ever.","It lingers and catches up, looks around, nods, breathes and blinks. It never repeats.","Opus"),
(40,"Title: rain and stars","F",0,"The same 12 seconds of rain, for ever.","New rain for hours, gusts of wind, stars that flicker, uneven rings.","Opus, Astra"),
]
L=[("Drop warning","The dark spot, the closing ring and the streak are your countdown. They must look the same every time."),
("Hunter's strike line","It shows where it will bite. Same reason."),
("Heartbeat ring","Already live: it beats faster the closer an enemy gets."),
("Ghost of your best run, shadows, sinking bodies","No rules of their own. They swim like the new fish, so they follow 15."),
("Your fish's wobble","Already live: a spring that stretches with speed."),
("Waves","Already live: real waves that bounce off the edge."),
("Your time at the end","Already live: it rides the waves."),
("The 17 eaters and their bubbles","Already procedural."),
("Opening drop","Half a second that says go. It gets the new splash for free."),
("Rewind","It plays your end backwards. It gets the new splashes and fish for free."),
("Dive from the title","A short, clear move. It gets the new title for free."),
("Clock, TAP TO PLAY, initials, top 10","Text and buttons. You need to read them."),
("Small wake rings","Four pixels wide. Too small to show a difference."),
]
T={"F":"Today: always the same","S":"Today: varies a little"}
art=''.join(f'''<article id="s{n}"><h2><b>{n}</b> {t}{'<i>I would start here</i>' if f else ''}</h2><div class="v"><figure><canvas aria-label="{t}, today"></canvas><figcaption>Today</figcaption></figure><figure><canvas aria-label="{t}, procedural sketch"></canvas><figcaption>Procedural</figcaption></figure></div><dl><dt>{T[k]}</dt><dd>{a}</dd><dt>Procedural</dt><dd>{b2}</dd></dl><div class="s"><button class="p" id="p{n}" aria-pressed="false">Pick {n}</button><button class="n" id="n{n}">Next one</button><small>Idea: {w}</small></div></article>''' for n,t,k,f,a,b2,w in I)
left=''.join(f'<li><b>{t}</b><span>{r}</span></li>' for t,r in L)
html='''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Everything else, procedural</title>
<meta name="claude:search" content="A review of 26 small animations of a black and white pixel pond game, each shown twice: as it is today, and as a live procedural sketch that is never the same twice. Move over a pond to swim the fish, tap to let a drop fall, pick the ones you like and copy the list of numbers. Black page, white pixels, monospace type.">
<style>
'''+font+'''
:root{color-scheme:dark}*{box-sizing:border-box;min-width:0}
body{margin:0;background:#000;color:#eee;font:15px/1.5 GM,"Geist Mono",ui-monospace,monospace;overflow-x:clip;padding-bottom:88px}
header,main,section{max-width:1240px;margin:auto;padding:0 16px}
header{display:flex;flex-wrap:wrap;gap:16px 32px;align-items:end;justify-content:space-between;padding-top:28px}
h1{font-size:clamp(26px,4vw,38px);line-height:1.1;font-weight:500;margin:0 0 8px;letter-spacing:-.02em}
p{margin:0;color:#aaa;max-width:64ch}nav{display:flex;gap:8px;flex-wrap:wrap}
button{min-height:44px;padding:0 14px;background:#000;color:#bbb;border:1px solid #333;border-radius:4px;font:inherit;font-size:14px;cursor:pointer;flex:none}
button[aria-pressed=true]{color:#fff;border-color:#f06b42}button:focus-visible{outline:1px solid #f06b42;outline-offset:2px}
main{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,480px),1fr));gap:56px 36px;padding-block:36px 56px}
h2{font-size:19px;line-height:1.3;font-weight:500;margin:0 0 10px;display:flex;flex-wrap:wrap;gap:2px 10px;align-items:baseline}h2 b{font-weight:500;color:#888}h2 i{font-style:normal;font-size:13px;color:#f06b42;margin-left:auto}
.v{display:grid;grid-template-columns:1fr 1fr;gap:8px}figure{margin:0}figcaption{color:#999;font-size:13px;padding-top:5px}
canvas{display:block;width:100%;aspect-ratio:1;image-rendering:pixelated;border:1px solid #2a2a2a;cursor:crosshair;touch-action:pan-y}
dl{margin:10px 0 12px}dt{color:#888;font-size:13px}dd{margin:0 0 8px;color:#ccc}
.s{display:flex;gap:8px;align-items:center;flex-wrap:wrap}small{color:#888;font-size:13px;margin-left:auto}
section{padding-bottom:56px}ul{list-style:none;margin:0;padding:0;border-top:1px solid #222}li{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,2fr);gap:4px 24px;padding:12px 0;border-bottom:1px solid #222}li b{font-weight:500}li span{color:#aaa}
section h2{margin-bottom:12px}@media(max-width:600px){li{grid-template-columns:1fr}}
#bar{position:fixed;inset:auto 0 0;background:#000;border-top:1px solid #333;padding:10px 16px}#bar>div{max-width:1208px;margin:auto;display:flex;gap:12px;align-items:center;justify-content:space-between}#out{color:#ddd;overflow-wrap:anywhere;user-select:all}
</style></head><body>
<header><div><h1>Everything else, procedural</h1><p>Left is the real game today. Right is the same moment with new rules, on the real game too. Not live yet. The new fish and splashes show up in every pond on the right. Move over a pond to swim the fish. Tap to let a drop fall.</p></div>
<nav><button id="slow" aria-pressed="false">Slow</button><button id="all">Pick all</button></nav></header>
<main>'''+art+'''</main>
<section><h2>Better left alone</h2><ul>'''+left+'''</ul></section>
<div id="bar"><div><span id="out" aria-live="polite">Nothing picked yet</span><button id="copy">Copy</button></div></div>
<script>
// Both sides are the real game, compiled twice: OLD is what is live, NEW has the sketches (branch t3/procedural-everything).
const OLD = "'''+b('old')+'''"
const NEW = "'''+b('a')+'''"
'''+sc+'''
{
const $ = s => document.querySelector(s), bytes = s => Uint8Array.from(atob(s), c => c.charCodeAt(0))
const W = 540, H = 720, calm = matchMedia('(prefers-reduced-motion: reduce)').matches ? 1 : 0
let slow = false, last = 0
const start = async () => {
  const kits = await Promise.all([OLD, NEW].map(async s => {
    const e = (await WebAssembly.instantiate(bytes(s), {})).instance.exports
    e.__wasm_call_ctors()
    return { e, px: e.blood_alloc(180 * 240 * 4, 16), big: e.blood_alloc(W * H * 4, 16) }
  }))
  const items = [...document.querySelectorAll('article')].map(el => {
    const id = +el.id.slice(1), c = SC[id], k = id > 38 ? 4 : 3, size = c.c[2] * k
    const sides = [...el.querySelectorAll('canvas')].map((cv, i) => {
      cv.width = cv.height = size
      const { e } = kits[i]
      return { cv, g: cv.getContext('2d'), img: new ImageData(size, size), kit: kits[i], st: e.blood_alloc(e.state_bytes(), 16) >>> 0, wa: e.blood_alloc(400000, 16) >>> 0 }
    })
    const it = { el, id, c, k, size, sides, take: -1, t: 0, seen: false, hand: null, taps: 0 }
    for (const s of sides) {
      const at = ev => { const r = s.cv.getBoundingClientRect(); return [c.c[0] + (ev.clientX - r.left) / r.width * c.c[2], c.c[1] + (ev.clientY - r.top) / r.height * c.c[2]] }
      s.cv.onpointermove = ev => { it.hand = at(ev) }
      s.cv.onpointerleave = () => { it.hand = null }
      s.cv.onclick = ev => { const [x, y] = at(ev); it.taps++; if (id < 39) for (const q of sides) q.kit.e.tap_drop(q.st, x, y, it.taps) }
    }
    el.querySelector('.n').onclick = () => next(it)
    return it
  })
  const next = it => {
    it.take++; it.t = 0
    const n = it.c.t ? it.c.t[it.take % it.c.t.length] : it.take
    it.n = n
    for (const s of it.sides) {
      const { e } = s.kit
      new Uint8Array(e.memory.buffer, s.wa, 400000).fill(0)
      e.set_env(s.st, 0, 0, 0, 0, 0x414141, calm); e.stage(s.st, it.id, n)
    }
  }
  const draw = (it, ms) => {
    const to = it.id > 38 ? null : it.hand || it.c.p?.(it.t, it.n), [x0, y0] = it.c.c, { size, k } = it
    for (const s of it.sides) {
      const { e, px, big } = s.kit
      e.tick(s.st, px, ms, to ? 32 : 0, to ? Math.max(0, to[0]) | 0 : 0, to ? Math.max(0, to[1]) | 0 : 0)
      e.compose(s.st, px, big, s.wa)
      const from = new Uint32Array(e.memory.buffer, big, W * H), out = new Uint32Array(s.img.data.buffer)
      for (let y = 0; y < size; y++) out.set(from.subarray((y0 * k + y) * W + x0 * k, (y0 * k + y) * W + x0 * k + size), y * size)
      s.g.putImageData(s.img, 0, 0)
    }
    it.t += ms / 1000
    if (it.t > it.c.s + (it.hand ? 2 : 0)) next(it)
  }
  const io = new IntersectionObserver(es => es.forEach(v => { items.find(i => i.el === v.target).seen = v.isIntersecting }), { rootMargin: '-8% 0px' })
  items.forEach(it => { next(it); draw(it, 16); io.observe(it.el) })
  const loop = now => {
    const ms = Math.max(1, Math.min(40, Math.round((now - last) / (slow ? 4 : 1))))
    last = now
    for (const it of items) if (it.seen) draw(it, ms)
    requestAnimationFrame(loop)
  }
  window.ponds = { items, next, draw }
  if (!window.HOLD) requestAnimationFrame(loop)
}
const picks = [...document.querySelectorAll('.p')], line = () => {
  const on = picks.filter(b => b.ariaPressed === 'true').map(b => b.id.slice(1))
  $('#out').textContent = on.length === picks.length ? 'Build all, 15 to 40' : on.length ? 'Build ' + on.join(', ') : 'Nothing picked yet'
  $('#all').textContent = on.length === picks.length ? 'Pick none' : 'Pick all'
  try { localStorage.setItem('picks-15-40', on.join()) } catch {}
}
let was = ''
try { was = localStorage.getItem('picks-15-40') || '' } catch {}
for (const b of picks) { b.ariaPressed = String(was.split(',').includes(b.id.slice(1))); b.onclick = () => { b.ariaPressed = String(b.ariaPressed !== 'true'); line() } }
$('#all').onclick = () => { const to = String(picks.some(b => b.ariaPressed !== 'true')); picks.forEach(b => { b.ariaPressed = to }); line() }
$('#slow').onclick = ev => { slow = !slow; ev.target.ariaPressed = String(slow) }
$('#copy').onclick = async () => {
  const text = $('#out').textContent
  let ok = false
  try { await navigator.clipboard.writeText(text); ok = true } catch {
    const a = Object.assign(document.createElement('textarea'), { value: text })
    document.body.append(a); a.select(); ok = document.execCommand('copy'); a.remove()
  }
  if (!ok) getSelection().selectAllChildren($('#out'))
  $('#copy').textContent = ok ? 'Copied' : 'Selected'; setTimeout(() => { $('#copy').textContent = 'Copy' }, 1500)
}
line()
start().catch(err => { $('h1').textContent = 'The ponds did not start: ' + err.message })
}
</script></body></html>'''
open('mockups/more-procedural-3.html','w').write(html); print(len(html))

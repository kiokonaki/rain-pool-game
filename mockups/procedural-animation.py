# Draws procedural-animation.gif: the same rain on two fish. Left replays one clip, right is moved by code.
# usage: procedural-animation.py out.gif GeistMono.ttf
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
P, G, TOP, SS = 396, 16, 92, 3                       # panel, gap, title height, drawing scale for smooth edges
TAKE, TAKES, HOLD = 120, 4, 60                       # frames a take (50 a second), takes, frames at the end
rng = np.random.default_rng(5)
T = np.linspace(0, 1, TAKE)
def noise(n):                                        # smooth randomness: random heights joined by soft curves
    h = rng.uniform(-1, 1, n + 1); x = T * n; i = np.minimum(x.astype(int), n - 1); f = x - i; f = f * f * (3 - 2 * f)
    return h[i] * (1 - f) + h[i + 1] * f
env = np.sin(np.pi * T).clip(0) ** .6
drops = [(66, 60), (58, 82), (76, 66), (62, 58)]     # where the rain lands, the same for both (panel is 132 wide)
fixed = (-16 + 164 * T, 70 + 16 * np.sin(T * 2 * np.pi), T * 34)
soft = np.hanning(17) / np.hanning(17).sum()
def live(d):
    x = -16 + 164 * (T + .085 * env * noise(4)); y = 70 + 40 * env * noise(3)
    near = np.exp(-((x - d[0]) / 26) ** 2); side = np.sign(np.interp(d[0], x, y) - d[1]) or 1
    y = y + side * near * np.maximum(0, 30 - np.abs(y - d[1]))          # it swerves round the drop
    y = np.convolve(np.pad(y, 8, mode="edge"), soft, "valid")
    return x, y.clip(14, 118), np.cumsum(.18 + .15 * (noise(5) + 1) + .25 * near)
right = [live(d) for d in drops]
Z = P / 132 * SS
def fish(dr, path, i):
    x, y, wag = path; a = np.arctan2(np.gradient(y)[i], np.gradient(x)[i]); c, s = np.cos(a), np.sin(a)
    at = lambda u, v: ((x[i] + u * c - v * s) * Z, (y[i] + u * s + v * c) * Z)
    u = np.linspace(11, -10, 40); bend = 2.8 * np.sin(wag[i] + u * .26) * np.clip((7 - u) / 16, 0, 1.2)
    w = 4.6 * np.sqrt(np.clip(1 - (u / 11.2) ** 2, 0, 1)) * (1 + .03 * u) + .5
    e = 2.8 * np.sin(wag[i] - 16 * .26) * 1.3
    dr.polygon([at(*q) for q in zip(u, bend + w)] + [at(-17, e + 5), at(-14, e), at(-17, e - 5)] + [at(*q) for q in zip(u[::-1], (bend - w)[::-1])], fill=245)
    for v in (-2, 2):
        X, Y = at(6.5, v); dr.ellipse((X - Z * .75, Y - Z * .75, X + Z * .75, Y + Z * .75), fill=0)
def panel(paths, k, i, fade):
    im = Image.new("L", (P * SS, P * SS), 6); dr = ImageDraw.Draw(im)
    for j in range(k + 1):
        n = i if j == k else TAKE
        if n > 1: dr.line([(a * Z, b * Z) for a, b in zip(*[p[:n] for p in paths[j][:2]])], fill=int(6 + 104 * fade), width=2 * SS, joint="curve")
    if i < TAKE:
        (dx, dy), q = drops[k], i - 38
        ring = lambda r, c, w: dr.ellipse(((dx - r) * Z, (dy - r) * Z, (dx + r) * Z, (dy + r) * Z), outline=c, width=w)
        if -28 < q < 0: r = 1 + (q + 28) * .08; dr.ellipse(((dx - r) * Z, (dy - r) * Z, (dx + r) * Z, (dy + r) * Z), fill=int(6 + 5 * (q + 28)))
        for lag in (0, 12):
            if 0 <= q - lag < 50: ring(2 + (q - lag) * .42, int(6 + 170 * (1 - (q - lag) / 50) ** 1.5), 2 * SS)
        fish(dr, paths[k], i)
    return im.resize((P, P), Image.LANCZOS)
def font(size, weight):
    f = ImageFont.truetype(sys.argv[2], size)
    try: f.set_variation_by_axes([weight])
    except OSError: pass
    return f
big, small = font(36, 600), font(23, 400)
pal = Image.new("P", (1, 1)); pal.putpalette([v for i in range(32) for v in [round(i * 255 / 31)] * 3] + [0] * 672)
frames = []
for f in range(TAKE * TAKES + HOLD):
    k, i = (f // TAKE, f % TAKE) if f < TAKE * TAKES else (TAKES - 1, TAKE)
    fade = 1 - max(0, f - TAKE * TAKES - HOLD * .6) / (HOLD * .4)
    im = Image.new("L", (P * 2 + G, TOP + P)); dr = ImageDraw.Draw(im)
    for s, (paths, a, b) in enumerate([([fixed] * TAKES, "Fixed clip", "same every time"), (right, "Procedural", "made live, always new")]):
        X = s * (P + G); im.paste(panel(paths, k, i, fade), (X, TOP))
        dr.text((X, 0), a, 245, big); dr.text((X, 48), b, 165, small)
        dr.rectangle((X, TOP, X + P - 1, TOP + P - 1), outline=60)
    frames.append(im.convert("RGB").quantize(palette=pal, dither=0))
frames[0].save(sys.argv[1], save_all=True, append_images=frames[1:], duration=20, loop=0, optimize=False)

# Draws procedural-animation.gif: the same rain on two fish. Left replays one clip, right is moved by code.
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
W, K, TAKE, TAKES, HOLD = 132, 3, 64, 4, 34          # panel in pixels, scale, frames a take, takes, frames at the end
rng = np.random.default_rng(int(sys.argv[2]) if len(sys.argv) > 2 else 5)
T = np.linspace(0, 1, TAKE)
def noise(n):                                        # smooth randomness: random heights joined by soft curves
    h = rng.uniform(-1, 1, n + 1); x = T * n; i = np.minimum(x.astype(int), n - 1); f = x - i; f = f * f * (3 - 2 * f)
    return h[i] * (1 - f) + h[i + 1] * f
env = np.sin(np.pi * T) ** .6
drops = [(66, 60), (58, 82), (76, 66), (62, 58)]     # where the rain lands, the same for both
fixed = (-14 + 160 * T, 70 + 16 * np.sin(T * 2 * np.pi), T * 34)
def live(d):
    x = -14 + 160 * (T + .085 * env * noise(4)); y = 70 + 40 * env * noise(3)
    near = np.exp(-((x - d[0]) / 26) ** 2); side = np.sign(np.interp(d[0], x, y) - d[1]) or 1
    y = y + side * near * np.maximum(0, 30 - np.abs(y - d[1]))          # it swerves round the drop
    return x, np.clip(y, 14, W - 14), np.cumsum(.35 + .3 * (noise(5) + 1) + .5 * near)
right = [live(d) for d in drops]
def fish(px, x, y, wag, i):
    a = np.arctan2(np.gradient(y)[i], np.gradient(x)[i]); X, Y = np.meshgrid(np.arange(W) + .5, np.arange(W) + .5)
    u = (X - x[i]) * np.cos(a) + (Y - y[i]) * np.sin(a); v = (Y - y[i]) * np.cos(a) - (X - x[i]) * np.sin(a)
    v = v - 2.6 * np.sin(wag[i] + u * .28) * np.clip((6 - u) / 16, 0, 1.2)
    body = (np.abs(u) < 11) & (np.abs(v) < 4.6 * np.sqrt(np.clip(1 - (u / 11) ** 2, 0, 1)) * (1 + .03 * u))
    px[body | ((u < -8) & (u > -16) & (np.abs(v) < (-u - 7) * .62))] = 255
    px[np.hypot(u - 6, np.abs(v) - 1.8) < 1] = 0
def panel(paths, k, i, fade):
    px = np.zeros((W, W), np.uint8)
    for j in range(k + 1):
        x, y, _ = paths[j]; n = i if j == k else TAKE
        for t in np.linspace(0, max(n - 1, 0), n * 5 + 1):
            a, b = int(np.interp(t, range(TAKE), x)), int(np.interp(t, range(TAKE), y))
            if 0 <= a < W and 0 <= b < W and (a + b) % 2 == 0: px[b, a] = 120 * fade
    if i < TAKE:
        d = drops[k]; g = np.hypot(*np.meshgrid(np.arange(W) - d[0], np.arange(W) - d[1])); q = i - 20
        if -14 < q < 0: px[(g < 1.5 + (q + 14) * .2)] = 150
        if 0 <= q < 26: px[(np.abs(g - 2 - q * .8) < .8) & (rng.random((W, W)) > q / 26)] = 190
        fish(px, *paths[k], i)
    return px
F = lambda n, b: ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/DejaVuSans{'-Bold' if b else ''}.ttf", n)
P, G, TOP = W * K, 16, 92
frames = []
for f in range(TAKE * TAKES + HOLD):
    k, i = (f // TAKE, f % TAKE) if f < TAKE * TAKES else (TAKES - 1, TAKE)
    fade = 1 - max(0, f - TAKE * TAKES - HOLD * .6) / (HOLD * .4)
    im = Image.new("L", (P * 2 + G, TOP + P)); dr = ImageDraw.Draw(im)
    for s, (paths, a, b) in enumerate([([fixed] * 4, "Fixed clip", "the same every time"), (right, "Procedural", "made live, new every time")]):
        im.paste(Image.fromarray(panel(paths, k, i, fade)).resize((P, P), 0), (s * (P + G), TOP))
        dr.text((s * (P + G) + 2, 2), a, 255, F(36, 1)); dr.text((s * (P + G) + 2, 48), b, 165, F(25, 0))
        dr.rectangle((s * (P + G), TOP, s * (P + G) + P - 1, TOP + P - 1), outline=60)
    frames.append(im.quantize(16))
frames[0].save(sys.argv[1], save_all=True, append_images=frames[1:], duration=40, loop=0, optimize=True)

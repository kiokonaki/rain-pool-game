"""out/*.wav -> ../public/sfx.mp3 + sfx.json, each sound as loud as the synth beep it replaced.
sfx.json: one row per sound id (the order of ORDER, ids from 1 as in game/types.blood):
[gain, start ms, then each take's length ms]. Takes sit 20 ms apart. The mp3 opens with a click at
30 ms: decoders pad an mp3 by different amounts, so the player counts from the click."""
import json, subprocess, wave
from pathlib import Path
import numpy as np
from scipy.signal import lfilter

SR = 48000
ORDER = "drop big star sink dive hunter puffer eel school tell puff kill pop tick far".split()
# the old Web Audio voices: (f0, amp, decay, delay); star was a two-partial tap
OLD = dict(drop=[(950, .32, 28, 0)], big=[(510, .5, 16, 0)], hunter=[(230, .3, 14, 0)], puffer=[(230, .3, 14, 0)],
           sink=[(170, .6, 9, 0), (1150, .14, 30, .3), (1150, .14, 30, .55), (1150, .14, 30, .85)], eel=[(145, .35, 8, 0)],
           school=[(1700, .07, 40, 0), (1700, .07, 40, .07), (1700, .07, 40, .14)], tell=[(1800, .06, 40, 0)],
           puff=[(310, .35, 18, 0)], kill=[(200, .4, 11, 0), (1250, .1, 30, .3)], pop=[(1350, .08, 35, 0)], tick=[(900, .15, 30, 0)])
# dB against the old one. The tell is a warning and was close to silent; school and pop were too.
# Low voices now have overtones that carry, so they come down a little.
# The rain falls hundreds of times a run, so it sits lower, and far drops lie well behind near ones.
TRIM = dict(drop=-8, far=-23, big=-9, star=-3, kill=-4, puff=-4, tell=6, school=4, pop=1, eel=-2, hunter=-1, puffer=-1)

def old(name):
    x = np.zeros(int(SR * 1.7))
    if name == 'star':
        for mul, a, d in ((1, .065, 30), (2.76, .0195, 55)):
            t = np.arange(int(.3 * SR)) / SR; x[:len(t)] += a * np.sin(2 * np.pi * 2500 * mul * t) * np.exp(-t * d)
        return x
    for f, a, d, at in OLD[name]:
        t = np.arange(int(7 / d * SR)) / SR; f_t = f * 1.8 - f * .8 * np.exp(-t * 45); i = int(at * SR)
        x[i:i + len(t)] += a * np.sin(2 * np.pi * np.cumsum(f_t) / SR) * np.minimum(1, t / .005) * np.exp(-np.maximum(0, t - .005) * d)
    return x

def loud(x):
    """BS.1770 K-weighting, loudest 100 ms, in dB"""
    y = lfilter([1.53512485958697, -2.69169618940638, 1.19839281085285], [1, -1.69065929318241, .73248077421585], np.pad(x, (0, 9600)))
    y = lfilter([1, -2, 1], [1, -1.99004745483398, .99007225036621], y)
    return 10 * np.log10(np.convolve(y ** 2, np.ones(4800) / 4800, 'valid').max() + 1e-12)

def take(path):
    f = wave.open(str(path)); b = np.frombuffer(f.readframes(f.getnframes()), 'u1').reshape(-1, 3).astype('i4')
    x = (b[:, 0] | b[:, 1] << 8 | (b[:, 2] ^ 128) - 128 << 16).reshape(-1, 2).mean(1) / 2 ** 23
    a = np.abs(x); on = np.nonzero(a > a.max() * .02)[0]
    x = x[max(0, on[0] - 24):min(len(x), np.nonzero(a > a.max() * .002)[0][-1] + 960)]
    x = x[:len(x) // 48 * 48].copy(); x[:24] *= np.linspace(0, 1, 24); x[-960:] *= np.linspace(1, 0, 960)
    return x

def takes(name): return [take(p) for p in sorted(Path('out').glob(f'{name}_*.wav'), key=lambda p: int(p.stem.split('_')[1]))]

def target(name): return loud(old('big')) + 1 if name == 'dive' else loud(old('drop' if name == 'far' else name)) + TRIM.get(name, 0)

if __name__ == '__main__':
    head = np.zeros(7200); head[1440:1488] = .9
    parts, rows, at = [head], [], len(head)
    for name in ORDER:
        xs = takes(name); peak = max(np.abs(x).max() for x in xs); xs = [x * .8 / peak for x in xs]
        ls = [loud(x) for x in xs]; gain = 10 ** ((target(name) - np.mean(ls)) / 20)
        rows.append([round(gain, 4), at // 48] + [len(x) // 48 for x in xs])
        for x in xs: parts += [x, np.zeros(960)]; at += len(x) + 960
        print(f'{name:7} {len(xs):2} takes  {np.mean([len(x) for x in xs])/48:5.0f} ms  spread {np.ptp(ls):4.1f} dB  gain {gain:.3f}  peak {gain*.8:.2f}')
    pcm = (np.concatenate(parts) * 32767).astype('<i2').tobytes()
    subprocess.run('ffmpeg -v error -y -f s16le -ar 48000 -ac 1 -i - -map_metadata -1 -c:a libmp3lame -q:a 4 ../public/sfx.mp3'.split(), input=pcm, check=True)
    Path('../public/sfx.json').write_text('[\n' + ',\n'.join(json.dumps(r, separators=(',', ':')) for r in rows) + '\n]\n')
    print(at / SR, 's', Path('../public/sfx.mp3').stat().st_size // 1024, 'KB')

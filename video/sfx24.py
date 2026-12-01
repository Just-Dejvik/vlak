# Hudba pro díl 24 (Barcelona vyhrála) – vlastní syntéza: španělská kytara (Karplus–Strong),
# andaluská kadence Am–G–F–E, kastaněty, tleskání, basa a kopák, 124 BPM.
# python3 sfx24.py music OUT.wav SECONDS
import sys, numpy as np
from sfx23 import SR, W, tt, env, bp, lp, hp, midi

rng = np.random.default_rng(24)

def pluck(f, d=1.2, bright=.5, vol=1.):
    n = int(d * SR); p = max(2, int(SR / f))
    buf = rng.uniform(-1, 1, p) * vol
    buf = lp(buf, 1500 + 5000 * bright) if p > 20 else buf
    out = np.zeros(n); k = .996 - .004 * (1 - bright)
    for i in range(n):
        out[i] = buf[i % p]
        buf[i % p] = k * .5 * (buf[i % p] + buf[(i + 1) % p])
    return out

def music(sec):
    BPM = 124; B = 60 / BPM; N = int(sec * SR); out = np.zeros(N)
    def put(sig, t0, v=1.):
        i = int(t0 * SR)
        if i >= N or i < 0: return
        j = min(N, i + len(sig)); out[i:j] += sig[:j - i] * v
    CH = [(45, [57, 60, 64, 69]), (43, [55, 59, 62, 67]), (41, [53, 57, 60, 65]), (40, [52, 56, 59, 64])]  # Am G F E
    kick = lambda: np.sin(2 * np.pi * np.cumsum(48 + 110 * np.exp(-tt(.35) * 30)) / SR) * np.exp(-tt(.35) * 8)
    clap = lambda: hp(rng.standard_normal(int(.12 * SR)), 1000) * (np.exp(-tt(.12) * 35) + .5 * np.exp(-np.maximum(0, tt(.12) - .012) * 45)) * .8
    cast = lambda: bp(rng.standard_normal(int(.03 * SR)), 2500, 7000) * np.exp(-tt(.03) * 160)
    MEL = [76, 77, 76, 74, 72, 74, 72, 71, 69, 0, 72, 71, 69, 68, 69, 0,
           76, 77, 79, 77, 76, 74, 72, 74, 76, 0, 77, 76, 74, 72, 71, 0]
    cache = {}
    def pl(m, d, br=.5):
        key = (m, round(d, 2), br)
        if key not in cache: cache[key] = pluck(midi(m), d, br)
        return cache[key]
    beats = int(sec / B) + 1
    for b in range(beats):
        t0 = b * B; bar, pos = divmod(b, 4); root, ch = CH[bar % 4]
        # rasgueado: na každou dobu rychlý strum, na 1 a 3 delší
        for s, m in enumerate(ch):
            put(pl(m, .9, .55), t0 + s * .012, .16 if pos in (0, 2) else .1)
        if pos == 3:
            for s, m in enumerate(reversed(ch)): put(pl(m, .5, .6), t0 + B / 2 + s * .01, .09)
        put(pl(root, B * 1.8, .3), t0, .32 if pos in (0, 2) else .18)   # basa
        if pos in (0, 2): put(kick(), t0, .75)
        if pos in (1, 3): put(clap(), t0, .45)
        for k in range(4):   # kastaněty v šestnáctinách, s přízvukem
            if (b + k) % 3 != 2: put(cast(), t0 + k * B / 4, .35 if k == 0 else .18)
        if b >= 8:   # melodie od 3. taktu
            for k in range(2):
                m = MEL[((b - 8) * 2 + k) % len(MEL)]
                if m: put(pl(m + 12, B * .9, .8), t0 + k * B / 2, .2)
    fade = int(1.4 * SR); out[-fade:] *= np.linspace(1, 0, fade)
    return out

if __name__ == "__main__":
    W(sys.argv[2], music(float(sys.argv[3])), .8)

# Hudba a zvukové efekty pro díl 21 („Most nad propastí“) – vše syntetizované, vlastní.
# python3 sfx21.py music OUT.wav SECONDS   → napínavá „dobrodružná“ hudba (d moll, 100 BPM)
# python3 sfx21.py sfx OUTDIR              → train, wind, creak, crack, fallwhistle, splash, bigsplash, crash, dice, hit, riser
import os, sys, numpy as np
from sfx23 import SR, W, tt, env, bp, lp, hp, midi, whistle, whoosh, pop, ding, drumroll

rng = np.random.default_rng(21)
noise = lambda n: rng.standard_normal(n)

# ---------- efekty ----------
def train(d=2.6):
    """rozjetý vlak: rytmické „ču-ču“ + dunění kol + klapání kolejnic"""
    t = tt(d); x = lp(noise(len(t)), 160) * 1.2
    k = 0.0
    while k < d:
        for off, a in ((0, 1), (.09, .7)):
            i = int((k + off) * SR); n = int(.12 * SR)
            if i + n < len(t): x[i:i + n] += bp(noise(n), 300, 2500) * np.exp(-np.arange(n) / SR * 22) * a * .9
        i = int((k + .2) * SR); n = int(.04 * SR)
        if i + n < len(t): x[i:i + n] += hp(noise(n), 1500) * np.exp(-np.arange(n) / SR * 60) * .6
        k += .27
    return x * np.minimum(1, t / .05) * np.minimum(1, (d - t) / .8).clip(0, 1)
def wind(d=3.0):
    t = tt(d); x = np.zeros(len(t)); seg = int(.05 * SR)
    src = noise(len(t) + seg)
    for i in range(0, len(t), seg):
        f = 460 + 200 * np.sin(2 * np.pi * .7 * i / SR) + 100 * np.sin(2 * np.pi * 1.9 * i / SR)
        s = bp(src[i:i + seg + 800], f * .6, f * 1.6)[:seg]; x[i:i + len(s)] += s[:len(x) - i]
    return x * np.sin(np.pi * t / d) ** .7
def creak(d=.9):
    """vrzání dřeva: pila nízkých pulzů s kolísající frekvencí"""
    t = tt(d); f = 70 + 45 * np.sin(2 * np.pi * 1.3 * t) + 25 * t
    ph = np.cumsum(f) / SR
    pulses = (np.sin(2 * np.pi * ph) > .92).astype(float)
    x = bp(pulses + noise(len(t)) * .05, 300, 2200) * 3
    x += bp(pulses, 900, 1800) * 1.5
    return x * np.sin(np.pi * t / d)
def crack():
    t = tt(.7)
    snap = hp(noise(len(t)), 1200) * np.exp(-t * 45) * 1.6
    splinter = np.zeros(len(t))
    for k in range(14):
        i = int(rng.uniform(.0, .35) * SR); n = int(.015 * SR)
        splinter[i:i + n] += bp(noise(n), 1500, 6000) * rng.uniform(.3, 1)
    thud = np.sin(2 * np.pi * np.cumsum(90 + 120 * np.exp(-t * 25)) / SR) * np.exp(-t * 14)
    return snap + splinter * np.exp(-t * 6) + thud * .9
def fallwhistle(d=1.5):
    t = tt(d); f = 1300 * np.exp(-t * 1.0) + 250
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * .6 + bp(noise(len(t)), 600, 2500) * .25
    return x * np.minimum(1, t / .05) * np.minimum(1, (d - t) / .2).clip(0, 1)
def splash(d=1.2, big=False):
    t = tt(d)
    body = bp(noise(len(t)), 400, 5000) * np.exp(-t * (3 if big else 6))
    low = lp(noise(len(t)), 200) * np.exp(-t * 4) * (3 if big else 1)
    drops = np.zeros(len(t))
    for k in range(40 if big else 12):
        i = int(rng.uniform(.05, d * .8) * SR); n = int(.03 * SR)
        if i + n < len(t):
            fr = rng.uniform(700, 2200); drops[i:i + n] += np.sin(2 * np.pi * fr * np.arange(n) / SR * (1 + np.arange(n) / n)) * np.exp(-np.arange(n) / SR * 90) * .5
    return body + low + drops
def crash(d=2.4):
    """zřícení mostu: lámání dřeva + dunění"""
    t = tt(d); x = np.zeros(len(t))
    for k in range(9):
        c = crack(); i = int(rng.uniform(0, 1.2) * SR); j = min(len(t), i + len(c)); x[i:j] += c[:j - i] * rng.uniform(.5, 1)
    rumble = lp(noise(len(t)), 120) * np.exp(-t * 1.3) * 3
    boom = np.sin(2 * np.pi * np.cumsum(40 + 60 * np.exp(-t * 10)) / SR) * np.exp(-t * 2.5) * 1.5
    return x + rumble + boom
def dice(d=1.0):
    t = tt(d); x = np.zeros(len(t)); k = 0.0; gap = .05
    while k < d - .05:
        i = int(k * SR); n = int(.025 * SR)
        x[i:i + n] += bp(noise(n), 1500, 7000) * np.exp(-np.arange(n) / SR * 120) * (1 - k / d * .5)
        k += gap * rng.uniform(.6, 1.4)
    return x
def hit():
    """filmový úder (bum) – kopák + nízký tón + šum"""
    t = tt(2.2)
    sub = np.sin(2 * np.pi * np.cumsum(35 + 90 * np.exp(-t * 18)) / SR) * np.exp(-t * 2.2)
    body = lp(noise(len(t)), 500) * np.exp(-t * 6) * .8
    tone = sum(np.sin(2 * np.pi * midi(m) * t) for m in (38, 45, 50)) * np.exp(-t * 1.6) * .25
    return sub * 1.4 + body + tone
def riser(d=1.8):
    t = tt(d); f = 200 * (8 ** (t / d))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * .3 + bp(noise(len(t)), 800, 6000) * (t / d) ** 2
    return x * (t / d) ** 1.5

# ---------- hudba ----------
def saw(freq, d, det=(1, 1.005, .995)):
    t = tt(d); ph = np.cumsum(np.full(len(t), freq)) / SR
    return sum(2 * ((ph * k) % 1) - 1 for k in det) / len(det)
def strings(m, d, vol=.1, att=.08):
    x = lp(saw(midi(m), d), 1800)
    t = tt(d); a = np.minimum(1, t / att) * np.minimum(1, (d - t) / .08).clip(0, 1)
    return x * a * vol
def music(sec):
    BPM = 100; B = 60 / BPM; N = int(sec * SR); out = np.zeros(N)
    def put(sig, t0, v=1.):
        i = int(t0 * SR)
        if i >= N or i < 0: return
        j = min(N, i + len(sig)); out[i:j] += sig[:j - i] * v
    kick = lambda: np.sin(2 * np.pi * np.cumsum(45 + 110 * np.exp(-tt(.4) * 28)) / SR) * np.exp(-tt(.4) * 7)
    tom = lambda f: np.sin(2 * np.pi * np.cumsum(f * (1 + .6 * np.exp(-tt(.35) * 30))) / SR) * np.exp(-tt(.35) * 9) + lp(noise(int(.35 * SR)), 900) * np.exp(-tt(.35) * 20) * .3
    hat = lambda: hp(noise(int(.04 * SR)), 7000) * np.exp(-tt(.04) * 90) * .35
    # d moll: Dm – Bb – F – C / Dm – Bb – Gm – A
    PROG = [(38, [62, 65, 69]), (34, [62, 65, 70]), (41, [60, 65, 69]), (36, [60, 64, 67]),
            (38, [62, 65, 69]), (34, [62, 65, 70]), (43, [62, 67, 70]), (45, [61, 64, 69])]
    LEAD = [74, 0, 72, 74, 77, 0, 76, 74, 70, 0, 69, 70, 72, 0, 0, 0,
            74, 0, 72, 74, 77, 0, 79, 81, 79, 0, 77, 76, 73, 0, 0, 0]
    beats = int(sec / B) + 1
    for b in range(beats):
        t0 = b * B; bar, pos = divmod(b, 4); root, ch = PROG[bar % 8]
        inten = min(1, b / 16)
        # ostinato smyčců (osminy) – „cválající“ vlak
        for k in range(2):
            m = root + 12 + (7 if (pos * 2 + k) % 4 == 3 else 0)
            put(strings(m, B / 2 * .9, .11, .01), t0 + k * B / 2)
        # pad
        if pos == 0:
            for m in ch: put(strings(m, B * 4, .045, .4), t0)
            put(strings(root, B * 4, .09, .2), t0)
        # bicí
        if pos in (0, 2): put(kick(), t0, .9)
        if pos == 3 or (bar % 2 == 1 and pos == 1): put(tom(110), t0 + B / 2, .5 * inten + .2)
        if b >= 4:
            for k in range(2): put(hat(), t0 + k * B / 2, .7)
        # melodie (od 3. taktu)
        if b >= 8:
            for k in range(2):
                m = LEAD[(b * 2 + k - 16) % len(LEAD)]
                if m: put(lp(saw(midi(m), B / 2 * 1.6, (1, 1.003)), 2600) * env(int(B / 2 * 1.6 * SR), .01, .5) * .085, t0 + k * B / 2)
    fade = int(1.2 * SR); out[-fade:] *= np.linspace(1, 0, fade)
    return out

if __name__ == "__main__":
    if sys.argv[1] == "music":
        W(sys.argv[2], music(float(sys.argv[3])), .8)
    else:
        d = sys.argv[2]; os.makedirs(d, exist_ok=True)
        for name, f in [("train", train), ("wind", wind), ("creak", creak), ("crack", crack), ("fallwhistle", fallwhistle),
                        ("splash", splash), ("bigsplash", lambda: splash(2.6, True)), ("crash", crash), ("dice", dice), ("hit", hit),
                        ("riser", riser), ("whistle", whistle), ("whoosh", whoosh), ("pop", pop), ("ding", ding), ("drumroll", drumroll)]:
            W(os.path.join(d, name + ".wav"), f())
        print("ok")

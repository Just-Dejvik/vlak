# Zvuky pro díl 29 (lavina): praskot desky, hukot laviny, dunivý náraz, lopata do sněhu, praskání ledu,
# horský vítr a tichá hudba (napjatý úvod, pak naděje). python3 sfx29.py
import os, wave
import numpy as np
from scipy.signal import butter, sosfilt

SR = 44100
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sfx29")
os.makedirs(D, exist_ok=True)
rng = np.random.default_rng(29)

def save(name, x, stereo=False):
    x = np.asarray(x, dtype=np.float64)
    m = np.max(np.abs(x)) or 1
    x = x / m * .95
    w = wave.open(os.path.join(D, name + ".wav"), "wb")
    w.setnchannels(2 if stereo else 1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes()); w.close()

def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], btype="band", fs=SR, output="sos"), x)
def lp(x, f, o=2): return sosfilt(butter(o, f, btype="low", fs=SR, output="sos"), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, btype="high", fs=SR, output="sos"), x)
t_ = lambda s: np.arange(int(SR * s)) / SR

# praskot sněhové desky: ostré lupnutí + rozběhlé praskání + hluboký „whump“
def crack():
    L = 1.6; t = t_(L); x = np.zeros_like(t)
    n = rng.standard_normal(len(t))
    x += hp(n, 1800) * np.exp(-t * 60) * 1.0
    for k in range(70):
        st = .02 + (k / 70) ** 1.4 * .9; i = int(st * SR); ln = int(.012 * SR)
        if i + ln < len(x): x[i:i + ln] += hp(rng.standard_normal(ln), 1200) * np.exp(-np.arange(ln) / SR * 300) * (1 - k / 90) * .7
    x += np.sin(2 * np.pi * 48 * t) * np.exp(-t * 5) * 1.3 * (t > .03)
    x += lp(n, 160) * np.exp(-t * 4) * 1.2
    return x

# hukot laviny: narůstající šum s dunivým spodkem a „šuměním“ prachu
def roar(L=7.0):
    t = t_(L); n = rng.standard_normal(len(t))
    env = np.clip(t / 3.0, 0, 1) ** 1.6 * np.clip((L - t) / 1.2, 0, 1)
    rum = lp(n, 90, 4) * 4 + lp(rng.standard_normal(len(t)), 240, 2) * 1.5
    hiss = bp(rng.standard_normal(len(t)), 900, 5000) * (.35 + .25 * np.sin(2 * np.pi * .7 * t) ** 2)
    trem = 1 + .25 * lp(rng.standard_normal(len(t)), 6) * 8
    return (rum * trem + hiss) * env

# náraz do vlaku: obrovské zadunění + plechové bouchání
def impact():
    L = 3.2; t = t_(L); n = rng.standard_normal(len(t))
    x = lp(n, 120, 4) * np.exp(-t * 1.4) * 6 + np.sin(2 * np.pi * 36 * t) * np.exp(-t * 2) * 1.5
    for k in range(9):
        st = .05 + k * .09 + rng.random() * .05; i = int(st * SR); ln = int(.25 * SR); tt = np.arange(ln) / SR
        f = 180 + rng.random() * 260
        x[i:i + ln] += (np.sin(2 * np.pi * f * tt) + .5 * np.sin(2 * np.pi * f * 2.7 * tt)) * np.exp(-tt * 18) * .6
    return x

# tichý dozvuk: vítr a jemné sypání sněhu
def settle(L=4.5):
    t = t_(L); n = rng.standard_normal(len(t))
    return bp(n, 400, 2500) * (np.exp(-t * .5)) * .5 + lp(n, 300) * np.exp(-t * 1.5) * .8

# lopata do sněhu
def shovel():
    L = .32; t = t_(L); n = rng.standard_normal(len(t))
    a = bp(n, 700, 3200) * np.exp(-t * 14) * (t < .2)
    b = bp(rng.standard_normal(len(t)), 300, 1200) * np.exp(-((t - .17) / .05) ** 2) * .7
    return a + b

# praskání ledu (zamrzání)
def frost(L=3.5):
    t = t_(L); x = np.zeros_like(t)
    for k in range(160):
        st = rng.random() * (L - .05); i = int(st * SR); ln = int(.02 * SR); tt = np.arange(ln) / SR
        f = 2500 + rng.random() * 5000
        x[i:i + ln] += np.sin(2 * np.pi * f * tt) * np.exp(-tt * 260) * (.3 + .7 * st / L)
    x += hp(rng.standard_normal(len(t)), 5000) * .05 * (t / L)
    return x

# hudba: tiché smyčce v moll (d moll), od 12,6 s přejde do naděje (F dur); pulz a tympány u laviny
def music(L=31.0):
    t = t_(L); y = np.zeros((len(t), 2))
    def pad(freqs, s, e, vol=.12):
        i0, i1 = int(s * SR), int(e * SR); tt = t[i0:i1] - s; ln = e - s
        env = np.minimum(1, tt / 1.2) * np.minimum(1, (ln - tt) / 1.0)
        for j, f in enumerate(freqs):
            ph = rng.random() * 6
            for d in (-.004, .004):
                w = np.sin(2 * np.pi * f * (1 + d) * tt + ph) + .35 * np.sin(4 * np.pi * f * (1 + d) * tt + ph) + .15 * np.sin(6 * np.pi * f * (1 + d) * tt)
                y[i0:i1, 0 if d < 0 else 1] += w * env * vol / len(freqs) * (1 + .15 * np.sin(2 * np.pi * .3 * tt + j))
    mid = lambda m: 440 * 2 ** ((m - 69) / 12)
    # úvod: klid (D moll, B dur), napětí
    pad([mid(50), mid(57), mid(62), mid(65)], 0, 2.4, .10)
    pad([mid(46), mid(53), mid(58), mid(62)], 2.2, 5.2, .13)
    pad([mid(45), mid(52), mid(57), mid(61), mid(64)], 5.0, 9.4, .15)
    pad([mid(50), mid(57), mid(62), mid(65)], 9.2, 12.8, .12)
    # naděje: F dur – C dur – D moll – B dur – F dur
    for (a, b, ch) in [(12.6, 15.6, [53, 60, 65, 69]), (15.4, 18.0, [48, 55, 64, 67]), (17.8, 21.0, [50, 57, 62, 65]), (20.8, 24.8, [46, 53, 62, 65]), (24.6, 31.0, [53, 60, 65, 69, 72])]:
        pad([mid(m) for m in ch], a, b, .14)
    # pulz (basový tón v osminách) od 12,6 s
    for k in range(int((L - 12.6) / .25)):
        st = 12.6 + k * .25; i = int(st * SR); ln = int(.2 * SR)
        if i + ln >= len(t): break
        tt = np.arange(ln) / SR; f = mid(38 if st < 15.4 else 36 if st < 17.8 else 38 if st < 20.8 else 34 if st < 24.6 else 41)
        v = np.sin(2 * np.pi * f * tt) * np.exp(-tt * 9) * .1
        y[i:i + ln] += v[:, None]
    # tympány při lavině
    for st in [3.16, 3.9, 4.5, 5.04, 5.3, 6.99]:
        i = int(st * SR); ln = int(1.2 * SR); tt = np.arange(ln) / SR
        v = (np.sin(2 * np.pi * 55 * tt) + .4 * np.sin(2 * np.pi * 82 * tt)) * np.exp(-tt * 3) * .35
        y[i:i + ln] += v[:, None]
    # zvonkohra (naděje)
    for k, m in enumerate([77, 81, 84, 81, 77, 76, 72, 74, 77, 81, 84, 89]):
        st = 12.8 + k * 1.5; i = int(st * SR); ln = int(1.4 * SR)
        if i + ln >= len(t): break
        tt = np.arange(ln) / SR; f = mid(m)
        v = (np.sin(2 * np.pi * f * tt) + .3 * np.sin(2 * np.pi * f * 3 * tt)) * np.exp(-tt * 3.5) * .05
        y[i:i + ln, 0] += v * .8; y[i:i + ln, 1] += v
    y = lp(y.T, 7000).T
    return y

if __name__ == "__main__":
    save("crack", crack()); save("roar", roar()); save("impact", impact()); save("settle", settle())
    save("shovel", shovel()); save("frost", frost())
    m = music()
    w = wave.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "music29.wav"), "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    m = m / np.max(np.abs(m)) * .9; w.writeframes((m * 32767).astype("<i2").tobytes()); w.close()
    print("ok")

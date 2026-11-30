# Hudba a zvukové efekty pro díl 23 („JSME V PAŘÍŽI!“) – vše syntetizované, vlastní (žádná cizí hudba).
# python3 sfx23.py music OUT.wav SECONDS   → slavnostní „pařížská“ hudba (harmonika, 120 BPM)
# python3 sfx23.py sfx OUTDIR              → whistle, firework, cheer, drumroll, ding, whoosh, pop
import os, sys, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt

SR = 44100
rng = np.random.default_rng(11)
def W(path, x, peak=.9):
    x = x / (np.max(np.abs(x)) + 1e-9) * peak
    wavfile.write(path, SR, (x * 32767).astype(np.int16))
def tt(d): return np.arange(int(d * SR)) / SR
def env(n, a=.005, d=.3):
    t = np.arange(n) / SR
    return np.minimum(1, t / a) * np.exp(-t / d)
def bp(x, lo, hi): return sosfilt(butter(2, [lo, hi], 'band', fs=SR, output='sos'), x)
def lp(x, f): return sosfilt(butter(2, f, 'low', fs=SR, output='sos'), x)
def hp(x, f): return sosfilt(butter(2, f, 'high', fs=SR, output='sos'), x)
def midi(m): return 440 * 2 ** ((m - 69) / 12)

# ---------- efekty ----------
def whistle():
    t = tt(1.6); a = np.minimum(1, t / .08) * np.minimum(1, (1.6 - t) / .35)
    f = 1 + .015 * np.minimum(1, t / .3)
    x = sum(np.sin(2 * np.pi * fr * f * t) * w for fr, w in [(466, 1), (587, .8), (698, .7), (932, .25)])
    x = x * a + bp(rng.standard_normal(len(t)), 800, 3000) * .35 * a
    return x
def firework():
    t1 = tt(.55); f = 500 + 1600 * (t1 / .55) ** 1.5
    launch = np.sin(2 * np.pi * np.cumsum(f) / SR) * .25 * np.minimum(1, t1 / .1)
    t2 = tt(1.6)
    boom = lp(rng.standard_normal(len(t2)), 300) * np.exp(-t2 * 5) * 3 + np.sin(2 * np.pi * 55 * t2) * np.exp(-t2 * 7)
    cr = (rng.random(len(t2)) > .993) * rng.standard_normal(len(t2)) * np.exp(-t2 * 2.2) * 2.5
    cr = hp(cr, 1500)
    return np.concatenate([launch, boom + cr])
def cheer(d=3.0):
    t = tt(d); x = np.zeros(len(t))
    for i in range(26):
        f0 = rng.uniform(300, 1400); ph = rng.uniform(0, 6)
        am = .5 + .5 * np.sin(2 * np.pi * rng.uniform(2, 6) * t + ph)
        x += bp(rng.standard_normal(len(t)), f0 * .8, f0 * 1.25) * am
    sw = np.minimum(1, t / .5) * np.minimum(1, (d - t) / 1.0)
    clap = np.zeros(len(t))
    for k in range(int(d * 14)):
        i = int(rng.uniform(0, d - .05) * SR); n = int(.02 * SR); clap[i:i + n] += hp(rng.standard_normal(n), 1200) * np.exp(-np.arange(n) / SR * 120)
    return (x * .6 + clap * .8) * sw
def drumroll(d=1.6):
    t = tt(d + 1.4); x = np.zeros(len(t))
    k = 0.0
    while k < d:
        i = int(k * SR); n = int(.06 * SR); amp = .25 + .75 * (k / d) ** 1.6
        x[i:i + n] += (rng.standard_normal(n) * .7 + np.sin(2 * np.pi * 200 * np.arange(n) / SR) * .3) * np.exp(-np.arange(n) / SR * 40) * amp
        k += .028 + .006 * rng.random()
    i = int(d * SR); n = len(t) - i
    crash = hp(rng.standard_normal(n), 3000) * np.exp(-np.arange(n) / SR * 2.0) * 1.3
    kick = np.sin(2 * np.pi * np.cumsum(50 + 100 * np.exp(-np.arange(n) / SR * 30)) / SR) * np.exp(-np.arange(n) / SR * 8)
    x[i:] += crash + kick
    return x
def ding():
    t = tt(1.2)
    return sum(np.sin(2 * np.pi * f * t) * w * np.exp(-t * dd) for f, w, dd in [(1318, 1, 3), (2637, .5, 5), (3951, .25, 7), (1975, .3, 4)])
def whoosh():
    t = tt(.45); x = rng.standard_normal(len(t))
    out = np.zeros(len(t)); seg = len(t) // 20
    for i in range(20):
        f = 400 + 3000 * (i / 20) ** 1.3
        s = bp(x[i * seg:(i + 1) * seg + 400], f * .7, f * 1.3)[:seg]
        out[i * seg:i * seg + len(s)] += s
    return out * np.sin(np.pi * t / t[-1])
def pop():
    t = tt(.4)
    return hp(rng.standard_normal(len(t)), 900) * np.exp(-t * 60) + np.sin(2 * np.pi * 140 * t) * np.exp(-t * 25) * .8

# ---------- hudba ----------
def accordion(freq, d, vol=.12):
    t = tt(d); vib = 1 + .004 * np.sin(2 * np.pi * 6 * t)
    ph = np.cumsum(freq * vib) / SR
    x = sum(((2 * ((ph * dt) % 1) - 1)) for dt in (1, 1.004, .996)) / 3
    x = lp(x, 3200) * (1 + .15 * np.sin(2 * np.pi * 5.5 * t))
    return x * env(len(t), .02, d * 2.5) * np.minimum(1, (d - t) / .03).clip(0, 1) * vol
def music(sec):
    BPM = 120; B = 60 / BPM; N = int(sec * SR); out = np.zeros(N)
    def put(sig, t0, v=1.):
        i = int(t0 * SR)
        if i >= N: return
        j = min(N, i + len(sig)); out[i:j] += sig[:j - i] * v
    CH = [(48, [60, 64, 67]), (43, [59, 62, 67]), (45, [57, 60, 64]), (41, [57, 60, 65])]   # C G Am F
    MEL = [76, 74, 72, 74, 76, 76, 76, 0, 74, 74, 74, 0, 76, 79, 79, 0, 76, 74, 72, 74, 76, 76, 76, 76, 74, 74, 76, 74, 72, 0, 0, 0]
    kick = lambda: np.sin(2 * np.pi * np.cumsum(50 + 110 * np.exp(-tt(.3) * 30)) / SR) * np.exp(-tt(.3) * 9)
    snr = lambda: rng.standard_normal(int(.18 * SR)) * np.exp(-tt(.18) * 20) * .6
    hat = lambda: hp(rng.standard_normal(int(.05 * SR)), 6000) * np.exp(-tt(.05) * 70) * .4
    beats = int(sec / B)
    for b in range(beats):
        t0 = b * B; bar, pos = divmod(b, 4); root, ch = CH[bar % 4]
        if pos in (0, 2): put(kick(), t0, .8); put(accordion(midi(root - 12), B * .8, .25), t0)
        else:
            put(snr(), t0, .45)
            for m in ch: put(accordion(midi(m), B * .45, .07), t0)
        for k in range(2): put(hat(), t0 + k * B / 2, .5)
        if b >= 4:
            for k in range(2):
                m = MEL[(b * 2 + k) % len(MEL)]
                if m: put(accordion(midi(m), B / 2 * .95, .13), t0 + k * B / 2)
        if pos == 0 and bar % 2 == 0:
            for m in (84, 88, 91): put(np.sin(2 * np.pi * midi(m) * tt(1.2)) * np.exp(-tt(1.2) * 3) * .05, t0 + .02)
    fade = int(1.5 * SR); out[-fade:] *= np.linspace(1, 0, fade)
    return out

if __name__ == "__main__":
    if sys.argv[1] == "music":
        W(sys.argv[2], music(float(sys.argv[3])), .8)
    else:
        d = sys.argv[2]; os.makedirs(d, exist_ok=True)
        for name, f in [("whistle", whistle), ("firework", firework), ("cheer", cheer), ("drumroll", drumroll), ("ding", ding), ("whoosh", whoosh), ("pop", pop)]:
            W(os.path.join(d, name + ".wav"), f())
        print("ok")

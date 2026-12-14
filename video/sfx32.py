# Zvuky pro díl 32: psaní na klávesnici, chybové „bzzt“, křišťálové cinknutí diamantu, kulečník, fotbálek, šipka. python3 sfx32.py
import os, wave
import numpy as np
from scipy.signal import butter, sosfilt
SR = 44100
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sfx32"); os.makedirs(D, exist_ok=True)
rng = np.random.default_rng(32)
def save(name, x):
    x = np.asarray(x, float); x = x / (np.max(np.abs(x)) or 1) * .95
    w = wave.open(os.path.join(D, name + ".wav"), "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes()); w.close()
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], btype="band", fs=SR, output="sos"), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, btype="high", fs=SR, output="sos"), x)
def lp(x, f, o=2): return sosfilt(butter(o, f, btype="low", fs=SR, output="sos"), x)
t_ = lambda s: np.arange(int(SR * s)) / SR
def click(L=.05, f=3200):
    t = t_(L); n = rng.standard_normal(len(t)); return bp(n, f * .6, f * 1.6) * np.exp(-t * 160) + np.sin(2 * np.pi * 900 * t) * np.exp(-t * 300) * .3
# psaní: 8 úhozů po 0,09 s
x = np.zeros(int(SR * .9))
for i in range(8):
    c = click(f=2600 + rng.uniform(-500, 600)) * rng.uniform(.7, 1.0); s = int(i * .09 * SR); x[s:s + len(c)] += c
save("type", x)
# chyba: dvojité tupé bzučení
t = t_(.5); b = np.sign(np.sin(2 * np.pi * 140 * t)) * .5 + np.sin(2 * np.pi * 280 * t) * .3
env = ((t < .18) | ((t > .24) & (t < .42))).astype(float); env = lp(env, 60, 1)
save("buzz", lp(b * env, 2200))
# křišťál: zvonivé vysoké tóny s jiskřením
t = t_(2.4); x = np.zeros_like(t)
for f, a, d in [(2093, 1, 2.2), (2637, .7, 2.6), (3136, .6, 3.0), (4186, .45, 3.6), (5274, .3, 4.5)]:
    x += a * np.sin(2 * np.pi * f * t + rng.uniform(0, 6)) * np.exp(-t * d)
for k in range(26):
    s = int(rng.uniform(0, 1.6) * SR); c = np.sin(2 * np.pi * rng.uniform(5000, 9000) * t_(.12)) * np.exp(-t_(.12) * 40) * .25; x[s:s + len(c)] += c[:len(x) - s]
save("crystal", x)
# kulečník: cvaknutí dvou koulí
t = t_(.25); x = (np.sin(2 * np.pi * 2400 * t) + .6 * np.sin(2 * np.pi * 3700 * t)) * np.exp(-t * 70) + hp(rng.standard_normal(len(t)), 3000) * np.exp(-t * 400) * .5
save("clack", x)
# fotbálek: rychlé dřevěné ťuky + kutálení
x = np.zeros(int(SR * .7))
for i, s0 in enumerate([0, .12, .2, .33]):
    t = t_(.08); c = (np.sin(2 * np.pi * (520 + i * 60) * t) * np.exp(-t * 90) + bp(rng.standard_normal(len(t)), 600, 2500) * np.exp(-t * 120) * .6); s = int(s0 * SR); x[s:s + len(c)] += c
x += lp(rng.standard_normal(len(x)), 300) * np.exp(-t_(.7) * 3) * .15
save("foos", x)
# šipka: svist a zapíchnutí
t = t_(.55); x = bp(rng.standard_normal(len(t)), 1500, 6000) * np.clip((t - .0) / .3, 0, 1) * (t < .3) * .5
s = int(.3 * SR); tt = t_(.25); x[s:s + len(tt)] += (np.sin(2 * np.pi * 180 * tt) * np.exp(-tt * 35) + bp(rng.standard_normal(len(tt)), 200, 1800) * np.exp(-tt * 80) * .8)[:len(x) - s]
save("dart", x)
print("ok")

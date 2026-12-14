# Zvuky pro díl 33: řev raptora, rolničky, cinknutí činek. python3 sfx33.py
import os, wave
import numpy as np
from scipy.signal import butter, sosfilt
SR = 44100
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sfx33"); os.makedirs(D, exist_ok=True)
rng = np.random.default_rng(33)
def save(name, x):
    x = np.asarray(x, float); x = x / (np.max(np.abs(x)) or 1) * .95
    w = wave.open(os.path.join(D, name + ".wav"), "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes()); w.close()
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], btype="band", fs=SR, output="sos"), x)
t_ = lambda s: np.arange(int(SR * s)) / SR
# řev: šum přes formanty, pila s vibratem, obálka s nárůstem a doznělým koncem
t = t_(1.1); f0 = 180 + 120 * np.sin(np.pi * np.clip(t / 1.0, 0, 1)) + 12 * np.sin(2 * np.pi * 23 * t)
ph = 2 * np.pi * np.cumsum(f0) / SR; saw = 2 * ((ph / (2 * np.pi)) % 1) - 1
n = rng.standard_normal(len(t)); src = saw * .6 + n * .5
x = bp(src, 300, 900) * 1.0 + bp(src, 1100, 2200) * .7 + bp(n, 2500, 5000) * .25
env = np.clip(t / .12, 0, 1) * np.exp(-np.clip(t - .55, 0, None) * 4.5)
save("roar", np.tanh(x * env * 2.2))
# rolničky
x = np.zeros(int(SR * 1.6))
for k in range(14):
    s = int((k * .1 + rng.uniform(0, .03)) * SR); tt = t_(.5); f = rng.uniform(2600, 3600)
    c = (np.sin(2 * np.pi * f * tt) + .5 * np.sin(2 * np.pi * f * 2.76 * tt)) * np.exp(-tt * 14) * rng.uniform(.5, 1)
    x[s:s + len(c)] += c[:len(x) - s]
save("bells", x)
# kovové cinknutí činky
t = t_(.7); x = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, a, d in [(620, 1, 7), (1490, .6, 9), (2870, .4, 12), (4130, .25, 16)])
x += bp(rng.standard_normal(len(t)), 1500, 7000) * np.exp(-t * 90) * .6
save("clank", x)
print("ok")

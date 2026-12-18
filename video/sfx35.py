# Zvuky pro díl 35: tikání hodin, cinkání mincí, smutná trubka. python3 sfx35.py
import os, wave
import numpy as np
from scipy.signal import butter, sosfilt
SR = 44100
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sfx35"); os.makedirs(D, exist_ok=True)
rng = np.random.default_rng(35)
def save(name, x):
    x = np.asarray(x, float); x = x / (np.max(np.abs(x)) or 1) * .95
    w = wave.open(os.path.join(D, name + ".wav"), "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes()); w.close()
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], btype="band", fs=SR, output="sos"), x)
t_ = lambda s: np.arange(int(SR * s)) / SR
# tikání: 6 s, tik-tak po 0,5 s
x = np.zeros(int(SR * 6.0))
for i in range(12):
    s = int(i * .5 * SR); tt = t_(.06); f = 2800 if i % 2 == 0 else 2200
    c = (np.sin(2 * np.pi * f * tt) + bp(rng.standard_normal(len(tt)), 2000, 6000) * .6) * np.exp(-tt * 120)
    x[s:s + len(c)] += c
save("tick", x)
# mince
x = np.zeros(int(SR * 1.6))
for k in range(18):
    s = int(rng.uniform(0, 1.1) * SR); tt = t_(.4); f = rng.uniform(3000, 6000)
    c = (np.sin(2 * np.pi * f * tt) + .5 * np.sin(2 * np.pi * f * 1.47 * tt)) * np.exp(-tt * 18) * rng.uniform(.4, 1)
    x[s:s + len(c)] += c[:len(x) - s]
save("coins", x)
# smutná trubka: wah wah wah waaah
x = np.zeros(int(SR * 2.6)); p = 0
for i, (f, d) in enumerate([(392, .45), (370, .45), (349, .45), (330, 1.1)]):
    tt = t_(d); vib = 1 + (.012 * np.sin(2 * np.pi * 6 * tt) if i == 3 else 0)
    ph = 2 * np.pi * np.cumsum(f * vib * (1 - .03 * tt)) / SR; saw = 2 * ((ph / (2 * np.pi)) % 1) - 1
    tone = bp(saw, 300, 2200) * np.clip(tt / .03, 0, 1) * np.exp(-np.clip(tt - (d - .12), 0, None) * 20)
    s = int(p * SR); x[s:s + len(tone)] += tone; p += d + .03
save("sad", x)
print("ok")

# Zvuky pro díl 34: houkačka Gigantu (stejný akord jako na webu), čuchání páry, zvon. python3 sfx34.py
import os, wave
import numpy as np
from scipy.signal import butter, sosfilt
SR = 44100
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sfx34"); os.makedirs(D, exist_ok=True)
rng = np.random.default_rng(34)
def save(name, x):
    x = np.asarray(x, float); x = x / (np.max(np.abs(x)) or 1) * .95
    w = wave.open(os.path.join(D, name + ".wav"), "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes()); w.close()
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], btype="band", fs=SR, output="sos"), x)
t_ = lambda s: np.arange(int(SR * s)) / SR
# houkačka: tři pily 311/370/466 Hz přes pásmové filtry + dech páry
dur = 1.5; t = t_(dur); x = np.zeros_like(t)
for f0 in (311, 370, 466):
    f = f0 * (0.96 + 0.04 * np.clip(t / .12, 0, 1)) * (1 + .004 * np.sin(2 * np.pi * 5.5 * t))
    ph = 2 * np.pi * np.cumsum(f) / SR; saw = 2 * ((ph / (2 * np.pi)) % 1) - 1
    x += bp(saw, f0 * 1.3, f0 * 3.2) * .6
x += bp(rng.standard_normal(len(t)), 1800, 3400) * .22
env = np.clip(t / .09, 0, 1) * np.where(t > dur - .35, np.exp(-(t - (dur - .35)) * 9), 1)
save("horn", x * env)
# pára: syčení
t = t_(1.2); n = bp(rng.standard_normal(len(t)), 2500, 9000); save("steam", n * np.clip(t / .05, 0, 1) * np.exp(-t * 2.2))
# zvon
t = t_(1.6); x = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, a, d in [(880, 1, 2.2), (2210, .5, 3.5), (3520, .3, 5), (1320, .35, 2.8)])
save("bell", x)
# čuch-čuch (rozjezd)
x = np.zeros(int(SR * 2.4))
for i in range(10):
    s = int(i * (0.32 - i * .018) * SR + i * .02 * SR); tt = t_(.25)
    c = bp(rng.standard_normal(len(tt)), 300, 1400) * np.exp(-tt * 14)
    x[s:s + len(c)] += c[:len(x) - s] * (.6 + .04 * i)
save("chuff", x)
print("ok")

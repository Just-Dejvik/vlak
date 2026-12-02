# Efekty pro díl 25: cvrčci (prázdný vagón) a „ta-dá“ fanfára. Ostatní z sfx21/sfx23.
import os, sys, numpy as np
from sfx23 import SR, W, tt, midi, lp
def crickets(d=3.0):
    t = tt(d); x = np.zeros(len(t)); rng = np.random.default_rng(67)
    for f0, ph in ((4300, 0.0), (4700, .37)):
        k = ph
        while k < d - .3:
            for j in range(3):
                i = int((k + j * .055) * SR); n = int(.035 * SR)
                if i + n < len(t): x[i:i + n] += np.sin(2 * np.pi * f0 * np.arange(n) / SR) * np.sin(np.pi * np.arange(n) / n) * .5
            k += .62 + rng.uniform(-.05, .05)
    return x * np.minimum(1, t / .2) * np.minimum(1, (d - t) / .4).clip(0, 1)
def tada():
    out = np.zeros(int(1.6 * SR))
    def tone(m, t0, d, v):
        n = int(d * SR); tt_ = np.arange(n) / SR; f = midi(m)
        s = sum(np.sin(2 * np.pi * f * k * tt_) / k ** 1.2 for k in range(1, 7)) * np.minimum(1, tt_ / .015) * np.exp(-tt_ * 1.6) * v
        i = int(t0 * SR); out[i:i + n] += s[:len(out) - i]
    for m in (60, 64, 67): tone(m, 0, .16, .25)
    for m in (60, 64, 67, 72): tone(m, .17, 1.4, .3)
    return lp(out, 6000)
if __name__ == "__main__":
    d = sys.argv[1]; os.makedirs(d, exist_ok=True)
    W(os.path.join(d, "crickets.wav"), crickets()); W(os.path.join(d, "tada.wav"), tada()); print("ok")

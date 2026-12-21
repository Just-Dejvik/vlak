# Hudba a zvuky pro díl 36 – vlastní syntéza: hrací strojek, pizzicato, rolničky a jemný buben, 104 BPM.
import sys, numpy as np
from sfx23 import SR, W, tt, env, bp, lp, hp, midi
rng = np.random.default_rng(36)
def box(m, d=1.6):
    f = midi(m); t = tt(d)
    return (np.sin(2*np.pi*f*t)*np.exp(-t*3.2) + .32*np.sin(2*np.pi*f*3.01*t)*np.exp(-t*8) + .12*np.sin(2*np.pi*f*6.3*t)*np.exp(-t*18))*np.minimum(1, t*900)
def pizz(m, d=.55):
    f = midi(m); t = tt(d)
    return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(6+3*k))/k for k in range(1, 6))*np.minimum(1, t*500)
def jingle(): return bp(rng.standard_normal(int(.16*SR)), 5200, 11000)*np.exp(-tt(.16)*28)
def kick(): t = tt(.3); return np.sin(2*np.pi*np.cumsum(46+90*np.exp(-t*34))/SR)*np.exp(-t*10)
def brush(): return bp(rng.standard_normal(int(.2*SR)), 900, 5000)*np.exp(-tt(.2)*20)
def music(sec):
    B = 60/104; N = int(sec*SR); o = np.zeros(N)
    def put(s, t0, v):
        i = int(t0*SR)
        if 0 <= i < N: j = min(N, i+len(s)); o[i:j] += s[:j-i]*v
    CH = [(38, [62, 65, 69]), (34, [62, 65, 70]), (41, [60, 65, 69]), (36, [60, 64, 67])]      # Dm B F C
    MEL = [74, 0, 77, 76, 74, 0, 69, 0, 70, 0, 74, 72, 70, 0, 65, 0, 72, 0, 77, 0, 81, 79, 77, 0, 76, 0, 79, 0, 76, 74, 72, 0]
    for b in range(int(sec/B)+1):
        t0 = b*B; bar, p = divmod(b, 4); root, ch = CH[bar % 4]
        put(pizz(root if p in (0, 3) else root+7), t0, .34 if p == 0 else .2)
        for s, m in enumerate(ch): put(pizz(m, .35), t0+B/2+s*.006, .075)
        for k in range(2):
            m = MEL[(b*2+k) % 32]
            if m: put(box(m), t0+k*B/2, .15)
            put(jingle(), t0+k*B/2, .16 if k else .1)
        if b >= 4:
            if p in (0, 2): put(kick(), t0, .6)
            if p in (1, 3): put(brush(), t0, .2)
    w = o.copy()
    for d, g in ((.031, .2), (.047, .16), (.083, .12), (.127, .08)): n = int(d*SR); w[n:] += lp(o[:-n], 4200)*g
    f = int(1.2*SR); w[-f:] *= np.linspace(1, 0, f); return w
def flap(sec, dens):     # překlápění tabule: shluk suchých cvaknutí
    N = int(sec*SR); o = np.zeros(N)
    for _ in range(int(sec*dens)):
        t = rng.uniform(0, 1)**1.2*sec*.92; n = int(.018*SR); c = bp(rng.standard_normal(n), rng.uniform(900, 1700), rng.uniform(3200, 5600))*np.exp(-np.arange(n)/SR*330)
        i = int(t*SR); j = min(N, i+n); o[i:j] += c[:j-i]*rng.uniform(.4, 1)
    return o
def hoof(sec):
    N = int(sec*SR); o = np.zeros(N)
    for d in range(4):
        t = d*.05
        while t < sec-.1:
            for q in (0, .07, .13):
                i = int((t+q)*SR); n = int(.09*SR); s = lp(rng.standard_normal(n), 520)*np.exp(-np.arange(n)/SR*45); j = min(N, i+n)
                if i < N: o[i:j] += s[:j-i]*rng.uniform(.5, 1)
            t += .42
    return o
if __name__ == "__main__":
    k, out = sys.argv[1:3]
    W(out, {"music": lambda: music(float(sys.argv[3])), "flap": lambda: flap(float(sys.argv[3]), float(sys.argv[4])), "hoof": lambda: hoof(float(sys.argv[3]))}[k](), .8)

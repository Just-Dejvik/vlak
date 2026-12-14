# Smíchá hlas + hudbu (španělská kytara) + zvukové efekty pro díl 31 a vloží je do videa.
# python3 mix27.py VIDEO_IN VIDEO_OUT
import subprocess, sys, os
D = os.path.dirname(os.path.abspath(__file__))
X = lambda n: os.path.join(D, "sfx32", n + ".wav")
# díl 32: střihy 4.80, 9.51, 15.10, 17.11, 21.59, 27.49
EV = [
    ("hit", 0.0, .3), ("crystal", 0.0, .45), ("whoosh", 1.4, .25), ("ding", 2.4, .2),
    ("whoosh", 4.75, .35), ("count", 4.8, .3), ("tada", 5.7, .35), ("firework", 5.55, .3), ("firework", 5.8, .3), ("firework", 6.05, .3), ("cheer", 5.75, .22),
    ("whoosh", 6.5, .35), ("pop", 6.6, .3), ("shine", 6.75, .35),
    ("whoosh", 9.45, .3), ("pop", 9.6, .3), ("type", 10.06, .55), ("buzz", 12.23, .3),
    ("whoosh", 15.05, .3), ("riser", 15.1, .18), ("impact", 15.9, .45), ("crystal", 15.92, .45), ("shine", 16.0, .3),
    ("whoosh", 17.05, .3), ("crystal", 17.12, .3), ("whoosh", 18.38, .3), ("pop", 18.45, .3), ("whoosh", 19.55, .25), ("crystal", 19.6, .28), ("whoosh", 20.22, .25), ("ding", 20.3, .3),
    ("whoosh", 21.55, .3), ("train", 21.6, .25), ("whoosh", 24.22, .3), ("clack", 24.3, .5), ("foos", 25.0, .45), ("dart", 25.48, .5), ("whoosh", 26.47, .3), ("cheer", 26.55, .2), ("pop", 26.6, .3),
    ("whoosh", 27.45, .3), ("pop", 27.75, .4), ("shine", 27.85, .3), ("tada", 30.7, .3), ("firework", 30.69, .3), ("firework", 31.19, .3), ("firework", 31.79, .3), ("firework", 32.49, .25), ("cheer", 30.85, .2),
]
vin, vout = sys.argv[1], sys.argv[2]
args = ["ffmpeg", "-v", "error", "-y", "-i", vin, "-i", os.path.join(D, "voice32.wav"), "-i", os.path.join(D, "r32/music.wav")]
for f, _, _ in EV: args += ["-i", X(f)]
fc = ["[1:a]aresample=44100,volume=1.0[v]", "[2:a]volume=0.42,afade=t=out:st=32.6:d=1.3[m]"]
labs = ["[v]", "[m]"]
for i, (f, t, vol) in enumerate(EV):
    ms = int(t * 1000)
    fc.append(f"[{i + 3}:a]aresample=44100,volume={vol},adelay={ms}|{ms}[e{i}]"); labs.append(f"[e{i}]")
fc.append("".join(labs) + f"amix=inputs={len(labs)}:duration=longest:normalize=0,alimiter=limit=0.95[a]")
args += ["-filter_complex", ";".join(fc), "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", vout]
subprocess.run(args, check=True)
print("ok", vout)

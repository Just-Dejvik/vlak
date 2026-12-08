# Smíchá hlas + hudbu (španělská kytara) + zvukové efekty pro díl 29 a vloží je do videa.
# python3 mix27.py VIDEO_IN VIDEO_OUT
import subprocess, sys, os
D = os.path.dirname(os.path.abspath(__file__))
X = lambda n: os.path.join(D, "sfx29", n + ".wav")
# střihy: 2.97, 7.48, 13.24, 18.18, 22.47, 24.88, 28.28
EV = [
    ("wind", 0.0, .22), ("train", 0.0, .32), ("whistle", 1.1, .18),
    ("crack", 2.24, 1.0), ("hit", 2.27, .35),
    ("roar", 3.0, .95), ("whoosh", 3.12, .3),
    ("whoosh", 5.0, .25), ("impact", 6.38, 1.0),
    ("settle", 8.4, .6),
    ("whoosh", 9.22, .3), ("wind", 9.3, .3),
    ("whoosh", 12.58, .3), ("hit", 12.64, .35), ("pop", 14.37, .4), ("shine", 14.45, .25),
    ("shovel", 15.82, .55),
    ("shovel", 16.01, .55),
    ("shovel", 16.2, .55),
    ("shovel", 16.39, .55),
    ("shovel", 16.58, .55),
    ("shovel", 16.77, .55),
    ("shovel", 16.96, .55),
    ("shovel", 17.15, .55),
    ("shovel", 17.34, .55),
    ("shovel", 17.53, .55),
    ("shovel", 17.72, .55),
    ("whoosh", 17.88, .3), ("riser", 18.0, .2), ("hit", 19.47, .5),
    ("whoosh", 20.85, .3), ("shine", 21.9, .45), ("tada", 22.0, .3),
    ("whoosh", 24.64, .3), ("pop", 25.03, .45), ("frost", 26.0, .55), ("wind", 26.2, .3),
]
vin, vout = sys.argv[1], sys.argv[2]
args = ["ffmpeg", "-v", "error", "-y", "-i", vin, "-i", os.path.join(D, "voice29.mp3"), "-i", os.path.join(D, "music29.wav")]
for f, _, _ in EV: args += ["-i", X(f)]
fc = ["[1:a]aresample=44100,volume=1.0[v]", "[2:a]volume=0.5,afade=t=out:st=28.8:d=1.0[m]"]
labs = ["[v]", "[m]"]
for i, (f, t, vol) in enumerate(EV):
    ms = int(t * 1000)
    fc.append(f"[{i + 3}:a]aresample=44100,volume={vol},adelay={ms}|{ms}[e{i}]"); labs.append(f"[e{i}]")
fc.append("".join(labs) + f"amix=inputs={len(labs)}:duration=longest:normalize=0,alimiter=limit=0.95[a]")
args += ["-filter_complex", ";".join(fc), "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", vout]
subprocess.run(args, check=True)
print("ok", vout)

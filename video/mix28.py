# Smíchá hlas + hudbu (španělská kytara) + zvukové efekty pro díl 28 a vloží je do videa.
# python3 mix27.py VIDEO_IN VIDEO_OUT
import subprocess, sys, os
D = os.path.dirname(os.path.abspath(__file__))
X = lambda n: os.path.join(D, "sfx28", n + ".wav")
# střihy: 2.97, 7.48, 13.24, 18.18, 22.47, 24.88, 28.28
EV = [
    ("whoosh", 0.0, .3), ("train", 0.0, .4), ("whistle", 0.35, .35), ("wind", 1.4, .25), ("pop", 1.5, .25),
    ("whoosh", 4.32, .35), ("count", 4.6, .35), ("pop", 5.28, .25), ("pop", 5.98, .25), ("pop", 6.68, .25), ("pop", 7.38, .25), ("pop", 8.08, .25),
    ("hit", 8.36, .3), ("count", 8.4, .3), ("ding", 9.9, .35),
    ("whoosh", 11.62, .35), ("ding", 12.0, .25), ("pop", 14.51, .3), ("hit", 14.6, .2),
    ("whoosh", 17.2, .35), ("hit", 17.28, .45), ("drumroll", 17.6, .3), ("shine", 18.6, .45), ("tada", 20.85, .45), ("firework", 21.0, .3), ("firework", 21.5, .3), ("firework", 22.0, .3), ("shine", 22.5, .3), ("firework", 23.3, .25), ("firework", 23.7, .25),
    ("whoosh", 24.97, .35), ("riser", 25.0, .25), ("ding", 26.6, .3),
    ("whoosh", 27.15, .3), ("pop", 27.55, .45), ("firework", 27.6, .3), ("firework", 28.3, .3), ("cheer", 28.7, .25), ("firework", 29.0, .3), ("ding", 28.7, .3), ("firework", 30.2, .25), ("whistle", 30.4, .3),
]
vin, vout = sys.argv[1], sys.argv[2]
args = ["ffmpeg", "-v", "error", "-y", "-i", vin, "-i", os.path.join(D, "voice28.mp3"), "-i", os.path.join(D, "music28.wav")]
for f, _, _ in EV: args += ["-i", X(f)]
fc = ["[1:a]aresample=44100,volume=1.0[v]", "[2:a]volume=0.42,afade=t=out:st=30.6:d=1.0[m]"]
labs = ["[v]", "[m]"]
for i, (f, t, vol) in enumerate(EV):
    ms = int(t * 1000)
    fc.append(f"[{i + 3}:a]aresample=44100,volume={vol},adelay={ms}|{ms}[e{i}]"); labs.append(f"[e{i}]")
fc.append("".join(labs) + f"amix=inputs={len(labs)}:duration=longest:normalize=0,alimiter=limit=0.95[a]")
args += ["-filter_complex", ";".join(fc), "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", vout]
subprocess.run(args, check=True)
print("ok", vout)

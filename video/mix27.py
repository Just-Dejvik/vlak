# Smíchá hlas + hudbu (španělská kytara) + zvukové efekty pro díl 27 a vloží je do videa.
# python3 mix27.py VIDEO_IN VIDEO_OUT
import subprocess, sys, os
D = os.path.dirname(os.path.abspath(__file__))
X = lambda n: os.path.join(D, "sfx27", n + ".wav")
# střihy: 2.97, 7.48, 13.24, 18.18, 22.47, 24.88, 28.28
EV = [
    ("riser", 0.0, .3), ("hit", 0.95, .35), ("tada", 1.25, .55), ("firework", 1.55, .35), ("firework", 1.9, .3), ("cheer", 1.3, .35), ("firework", 2.3, .3),
    ("whoosh", 2.9, .35), ("count", 3.2, .4), ("ding", 5.4, .35), ("pop", 4.0, .4), ("pop", 5.35, .4),
    ("whoosh", 7.42, .35), ("pop", 7.65, .25), ("pop", 7.87, .25), ("pop", 8.09, .25), ("pop", 8.31, .25), ("pop", 8.53, .25), ("shine", 9.3, .45),
    ("whoosh", 10.2, .3), ("shine", 10.6, .35),
    ("whoosh", 13.18, .35), ("train", 13.24, .35), ("wind", 13.3, .25), ("whistle", 14.2, .3),
    ("whoosh", 18.12, .35), ("count", 18.4, .3), ("pop", 19.2, .3), ("pop", 19.9, .3), ("pop", 20.6, .3), ("pop", 21.3, .3), ("ding", 20.7, .3),
    ("whoosh", 22.41, .35), ("ding", 23.3, .3),
    ("whoosh", 24.82, .35), ("drumroll", 25.0, .25), ("hit", 26.1, .3),
    ("whoosh", 28.22, .35), ("pop", 29.42, .45), ("firework", 29.5, .3), ("firework", 30.2, .3), ("ding", 30.9, .35), ("firework", 30.9, .3), ("cheer", 31.0, .25), ("whistle", 32.4, .3),
]
vin, vout = sys.argv[1], sys.argv[2]
args = ["ffmpeg", "-v", "error", "-y", "-i", vin, "-i", os.path.join(D, "voice27.mp3"), "-i", os.path.join(D, "music27.wav")]
for f, _, _ in EV: args += ["-i", X(f)]
fc = ["[1:a]aresample=44100,volume=1.0[v]", "[2:a]volume=0.42,afade=t=out:st=33.0:d=1.0[m]"]
labs = ["[v]", "[m]"]
for i, (f, t, vol) in enumerate(EV):
    ms = int(t * 1000)
    fc.append(f"[{i + 3}:a]aresample=44100,volume={vol},adelay={ms}|{ms}[e{i}]"); labs.append(f"[e{i}]")
fc.append("".join(labs) + f"amix=inputs={len(labs)}:duration=longest:normalize=0,alimiter=limit=0.95[a]")
args += ["-filter_complex", ";".join(fc), "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", vout]
subprocess.run(args, check=True)
print("ok", vout)

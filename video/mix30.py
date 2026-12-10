# Smíchá hlas + hudbu (španělská kytara) + zvukové efekty pro díl 30 a vloží je do videa.
# python3 mix27.py VIDEO_IN VIDEO_OUT
import subprocess, sys, os
D = os.path.dirname(os.path.abspath(__file__))
X = lambda n: os.path.join(D, "sfx30", n + ".wav")
# střihy: 2.97, 7.48, 13.24, 18.18, 22.47, 24.88, 28.28
EV = [
    ("hit", 0.0, .5), ("tada", 0.05, .45), ("firework", .3, .35), ("firework", .7, .35), ("cheer", .2, .4), ("firework", 1.2, .3), ("firework", 1.9, .3), ("firework", 2.4, .3), ("firework", 3.0, .25),
    ("whoosh", 3.86, .35), ("count", 4.1, .4), ("ding", 6.2, .35), ("pop", 5.3, .4), ("pop", 7.17, .45),
    ("whoosh", 9.15, .35), ("drumroll", 9.3, .25), ("shine", 9.4, .4), ("pop", 13.38, .35), ("pop", 15.34, .35), ("pop", 16.25, .35), ("pop", 17.62, .35),
    ("whoosh", 18.7, .35), ("shine", 19.25, .45), ("ding", 21.6, .3),
    ("whoosh", 23.66, .35), ("count", 23.9, .3), ("pop", 24.42, .25), ("pop", 25.02, .25), ("pop", 25.62, .25), ("pop", 26.22, .25), ("pop", 26.82, .25),
    ("whoosh", 27.17, .35), ("train", 27.2, .3), ("whistle", 27.6, .3), ("ding", 29.75, .35),
    ("whoosh", 32.8, .35), ("riser", 32.9, .2), ("shine", 34.2, .4), ("firework", 35.45, .3), ("firework", 36.05, .3),
    ("whoosh", 37.15, .3), ("pop", 37.4, .45), ("firework", 37.5, .3), ("firework", 38.2, .3), ("cheer", 38.6, .25), ("firework", 38.9, .3), ("firework", 39.8, .25), ("whistle", 40.2, .3),
]
vin, vout = sys.argv[1], sys.argv[2]
args = ["ffmpeg", "-v", "error", "-y", "-i", vin, "-i", os.path.join(D, "voice30.mp3"), "-i", os.path.join(D, "music30.wav")]
for f, _, _ in EV: args += ["-i", X(f)]
fc = ["[1:a]aresample=44100,volume=1.0[v]", "[2:a]volume=0.42,afade=t=out:st=40.5:d=1.1[m]"]
labs = ["[v]", "[m]"]
for i, (f, t, vol) in enumerate(EV):
    ms = int(t * 1000)
    fc.append(f"[{i + 3}:a]aresample=44100,volume={vol},adelay={ms}|{ms}[e{i}]"); labs.append(f"[e{i}]")
fc.append("".join(labs) + f"amix=inputs={len(labs)}:duration=longest:normalize=0,alimiter=limit=0.95[a]")
args += ["-filter_complex", ";".join(fc), "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", vout]
subprocess.run(args, check=True)
print("ok", vout)

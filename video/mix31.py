# Smíchá hlas + hudbu (španělská kytara) + zvukové efekty pro díl 31 a vloží je do videa.
# python3 mix27.py VIDEO_IN VIDEO_OUT
import subprocess, sys, os
D = os.path.dirname(os.path.abspath(__file__))
X = lambda n: os.path.join(D, "sfx31", n + ".wav")
# střihy: 2.97, 7.48, 13.24, 18.18, 22.47, 24.88, 28.28
EV = [
    ("hit", 0.0, .35), ("whoosh", 0.72, .3), ("whoosh", 1.47, .3), ("whoosh", 2.22, .3), ("pop", 0.1, .25),
    ("whoosh", 3.12, .35), ("train", 3.2, .25), ("pop", 4.6, .4), ("shine", 4.7, .3),
    ("whoosh", 7.88, .3), ("pop", 7.95, .45), ("whoosh", 9.03, .3), ("pop", 9.1, .45), ("whoosh", 10.2, .3), ("pop", 10.28, .45), ("whoosh", 11.23, .3), ("pop", 11.3, .45),
    ("whoosh", 13.15, .35), ("pop", 13.25, .3), ("pop", 13.37, .3), ("pop", 13.49, .3), ("pop", 13.61, .3), ("ding", 13.8, .3),
    ("whoosh", 14.95, .35), ("riser", 15.0, .2), ("shine", 16.8, .45), ("tada", 16.9, .35), ("firework", 16.9, .3), ("firework", 17.5, .3), ("firework", 18.2, .3),
    ("whoosh", 19.25, .3), ("count", 19.6, .3), ("pop", 21.6, .45), ("firework", 21.7, .3), ("firework", 22.3, .3), ("cheer", 21.8, .25), ("firework", 22.9, .25), ("whistle", 23.0, .25),
]
vin, vout = sys.argv[1], sys.argv[2]
args = ["ffmpeg", "-v", "error", "-y", "-i", vin, "-i", os.path.join(D, "voice31.mp3"), "-i", os.path.join(D, "music31.wav")]
for f, _, _ in EV: args += ["-i", X(f)]
fc = ["[1:a]aresample=44100,volume=1.0[v]", "[2:a]volume=0.42,afade=t=out:st=22.8:d=1.0[m]"]
labs = ["[v]", "[m]"]
for i, (f, t, vol) in enumerate(EV):
    ms = int(t * 1000)
    fc.append(f"[{i + 3}:a]aresample=44100,volume={vol},adelay={ms}|{ms}[e{i}]"); labs.append(f"[e{i}]")
fc.append("".join(labs) + f"amix=inputs={len(labs)}:duration=longest:normalize=0,alimiter=limit=0.95[a]")
args += ["-filter_complex", ";".join(fc), "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", vout]
subprocess.run(args, check=True)
print("ok", vout)

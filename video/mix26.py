# Smíchá hlas + hudbu + zvukové efekty pro díl 26 a vloží je do videa.
# python3 mix23.py VIDEO_IN VIDEO_OUT
import subprocess, sys, os
D = os.path.dirname(os.path.abspath(__file__))
X = lambda n: os.path.join(D, "sfx26", n + ".wav")
EV = [
    ("train", 0.0, .55), ("whistle", 0.1, .4), ("whistle", 1.3, .3),
    ("whoosh", 2.2, .35), ("creak", 2.5, .6), ("creak", 3.2, .55), ("crack", 3.7, .45), ("creak", 4.1, .65),
    ("crash", 4.83, .9), ("hit", 4.85, .8), ("crack", 5.0, .7), ("hit", 5.9, .45),
    ("whoosh", 6.0, .35), ("wind", 6.18, .5), ("creak", 6.6, .5), ("creak", 8.0, .45),
    ("whoosh", 9.75, .35), ("hit", 10.25, .6),
    ("whoosh", 13.3, .35), ("creak", 13.95, .3),("creak", 14.79, .3),("creak", 15.63, .3),("creak", 16.47, .3),("pop", 13.95, .22),("pop", 14.37, .22),("pop", 14.79, .22),("pop", 15.21, .22),("pop", 15.63, .22),("pop", 16.05, .22),("pop", 16.47, .22),("pop", 16.89, .22),
    ("whoosh", 17.0, .35), ("riser", 17.2, .5), ("ding", 17.45, .3),
    ("whoosh", 19.72, .35), ("tada", 21.38, .6), ("firework", 21.28, .35), ("firework", 21.68, .35), ("cheer", 21.5, .3), ("pop", 23.08, .45), ("firework", 23.18, .3),
    ("whoosh", 25.2, .35), ("pop", 26.79, .45), ("hit", 29.14, .5), ("cheer", 29.2, .35),
]
vin, vout = sys.argv[1], sys.argv[2]
args = ["ffmpeg", "-v", "error", "-y", "-i", vin, "-i", os.path.join(D, "voice26.mp3"), "-i", os.path.join(D, "music26.wav")]
for f, _, _ in EV: args += ["-i", X(f)]
fc = ["[1:a]aresample=44100,volume=1.0[v]", "[2:a]volume=0.5[m]"]
labs = ["[v]", "[m]"]
for i, (f, t, vol) in enumerate(EV):
    ms = int(t * 1000)
    fc.append(f"[{i + 3}:a]volume={vol},adelay={ms}|{ms}[e{i}]"); labs.append(f"[e{i}]")
fc.append("".join(labs) + f"amix=inputs={len(labs)}:duration=first:normalize=0,alimiter=limit=0.95[a]")
# délku určuje hudba (pokrývá celé video); ořízne se na délku videa
args += ["-filter_complex", ";".join(fc).replace("duration=first", "duration=longest"), "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", vout]
subprocess.run(args, check=True)
print("ok", vout)

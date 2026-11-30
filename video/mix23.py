# Smíchá hlas + hudbu + zvukové efekty pro díl 23 a vloží je do videa.
# python3 mix23.py VIDEO_IN VIDEO_OUT
import subprocess, sys, os
D = os.path.dirname(os.path.abspath(__file__))
X = lambda n: os.path.join(D, "sfx23", n + ".wav")
EV = [  # (soubor, čas, hlasitost)
    ("whistle", 0.0, .45), ("firework", 0.0, .5), ("firework", .35, .45), ("firework", .8, .5), ("firework", 1.3, .4), ("cheer", .6, .35),
    ("whoosh", 1.5, .4),
    ("drumroll", 7.94 - 1.6, .55), ("cheer", 7.94, .5), ("firework", 5.21 + 2.18, .45), ("firework", 5.21 + 2.53, .45), ("firework", 5.21 + 3.03, .4), ("pop", 7.94, .5),
    ("whoosh", 9.85, .4), ("whoosh", 13.15, .4), ("pop", 14.61, .5),
    ("whoosh", 15.8, .35), ("ding", 15.91, .45), ("ding", 17.82, .45), ("ding", 19.27, .45),
    ("pop", 21.81, .4), ("pop", 22.64, .4), ("pop", 23.54, .4),
    ("whoosh", 24.36, .4), ("pop", 24.62, .45), ("firework", 25.02, .4), ("firework", 25.72, .4), ("firework", 26.42, .4), ("cheer", 26.2, .3),
]
vin, vout = sys.argv[1], sys.argv[2]
args = ["ffmpeg", "-v", "error", "-y", "-i", vin, "-i", os.path.join(D, "voice23.mp3"), "-i", os.path.join(D, "music23.wav")]
for f, _, _ in EV: args += ["-i", X(f)]
fc = ["[1:a]aresample=44100,volume=1.0[v]", "[2:a]volume=0.55[m]"]
labs = ["[v]", "[m]"]
for i, (f, t, vol) in enumerate(EV):
    ms = int(t * 1000)
    fc.append(f"[{i + 3}:a]volume={vol},adelay={ms}|{ms}[e{i}]"); labs.append(f"[e{i}]")
fc.append("".join(labs) + f"amix=inputs={len(labs)}:duration=first:normalize=0,alimiter=limit=0.95[a]")
# délku určuje hudba (pokrývá celé video); ořízne se na délku videa
args += ["-filter_complex", ";".join(fc).replace("duration=first", "duration=longest"), "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", vout]
subprocess.run(args, check=True)
print("ok", vout)

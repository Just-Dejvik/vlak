# Smíchá hlas + hudbu + zvukové efekty pro díl 24 a vloží je do videa.
# python3 mix23.py VIDEO_IN VIDEO_OUT
import subprocess, sys, os
D = os.path.dirname(os.path.abspath(__file__))
X = lambda n: os.path.join(D, "sfx24", n + ".wav")
EV = [  # (soubor, čas, hlasitost) – časy v hotovém videu
    ("whoosh", 0.0, .35), ("hit", 0.15, .45), ("pop", 1.66, .3),
    ("whoosh", 3.3, .4), ("pop", 3.63, .5), ("ding", 4.55, .35), ("pop", 5.9, .5), ("ding", 6.9, .35),
    ("drumroll", 7.30, .6), ("firework", 8.43, .45), ("firework", 8.73, .45), ("firework", 9.18, .4), ("firework", 9.58, .4), ("cheer", 8.9, .5),
    ("whoosh", 10.35, .4), ("firework", 10.53, .4), ("firework", 10.83, .4), ("firework", 11.23, .35), ("cheer", 10.6, .35),
    ("whoosh", 12.6, .4), ("whistle", 12.85, .35), ("train", 12.76, .4), ("pop", 12.78, .3), ("pop", 13.81, .3), ("pop", 14.51, .3), ("ding", 15.21, .35),
    ("whoosh", 15.75, .4), ("pop", 16.16, .35), ("ding", 17.16, .4),
    ("whoosh", 19.36, .4), ("ding", 20.07, .3), ("ding", 20.87, .3), ("ding", 21.67, .3), ("ding", 22.47, .3),
    ("whoosh", 22.92, .4), ("whoosh", 24.95, .4), ("pop", 25.31, .45),
    ("firework", 25.71, .4), ("firework", 26.41, .4), ("firework", 27.11, .35), ("cheer", 26.2, .3),
]
vin, vout = sys.argv[1], sys.argv[2]
args = ["ffmpeg", "-v", "error", "-y", "-i", vin, "-i", os.path.join(D, "voice24.mp3"), "-i", os.path.join(D, "music24.wav")]
for f, _, _ in EV: args += ["-i", X(f)]
fc = ["[1:a]aresample=44100,volume=1.0[v]", "[2:a]volume=0.8[m]"]
labs = ["[v]", "[m]"]
for i, (f, t, vol) in enumerate(EV):
    ms = int(t * 1000)
    fc.append(f"[{i + 3}:a]volume={vol},adelay={ms}|{ms}[e{i}]"); labs.append(f"[e{i}]")
fc.append("".join(labs) + f"amix=inputs={len(labs)}:duration=first:normalize=0,alimiter=limit=0.95[a]")
# délku určuje hudba (pokrývá celé video); ořízne se na délku videa
args += ["-filter_complex", ";".join(fc).replace("duration=first", "duration=longest"), "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", vout]
subprocess.run(args, check=True)
print("ok", vout)

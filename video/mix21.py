# Smíchá hlas + hudbu + zvukové efekty pro díl 21 a vloží je do videa.
# python3 mix23.py VIDEO_IN VIDEO_OUT
import subprocess, sys, os
D = os.path.dirname(os.path.abspath(__file__))
X = lambda n: os.path.join(D, "sfx21", n + ".wav")
EV = [  # (soubor, čas, hlasitost) – časy v hotovém videu
    ("train", 0.0, .55), ("whistle", 0.05, .3),
    ("whoosh", .95, .4), ("hit", 1.25, .55), ("wind", 1.25, .45),
    ("whoosh", 2.2, .35), ("creak", 2.8, .5), ("fallwhistle", 3.1, .15), ("creak", 4.3, .45), ("fallwhistle", 4.9, .15), ("creak", 5.9, .5),
    ("whoosh", 7.26, .4), ("crack", 7.91, .75), ("fallwhistle", 8.0, .4), ("wind", 8.3, .3),
    ("whoosh", 9.95, .4), ("whistle", 10.6, .15), ("ding", 12.23, .3),
    ("whoosh", 14.53, .4), ("creak", 14.9, .3), ("pop", 16.04, .5), ("pop", 17.15, .5),
    ("whoosh", 18.22, .4), ("dice", 18.55, .35), ("dice", 19.7, .3), ("pop", 19.52, .5), ("pop", 20.42, .5),
    ("whoosh", 21.38, .4), ("train", 21.6, .5), ("creak", 21.8, .55),
    ("whoosh", 22.56, .35), ("crash", 23.31, .8), ("fallwhistle", 24.1, .45), ("hit", 24.64, .7), ("bigsplash", 25.66, .85),
]
vin, vout = sys.argv[1], sys.argv[2]
args = ["ffmpeg", "-v", "error", "-y", "-i", vin, "-i", os.path.join(D, "voiceV3.mp3"), "-i", os.path.join(D, "music21.wav")]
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

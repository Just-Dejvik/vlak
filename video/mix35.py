# Smíchá hlas + hudbu (španělská kytara) + zvukové efekty pro díl 31 a vloží je do videa.
# python3 mix27.py VIDEO_IN VIDEO_OUT
import subprocess, sys, os
D = os.path.dirname(os.path.abspath(__file__))
X = lambda n: os.path.join(D, "sfx35", n + ".wav")
# díl 33
EV = [
    ("bells", 0.0, .35), ("whoosh", 0.0, .25), ("whoosh", 2.03, .3), ("coins", 2.12, .45), ("shine", 2.3, .3),
    ("whoosh", 3.65, .3), ("train", 3.7, .3), ("tick", 3.84, .3), ("pop", 3.86, .25),
    ("whoosh", 6.66, .3), ("coins", 6.95, .4), ("shine", 7.3, .3),
    ("whoosh", 8.17, .3), ("crystal", 8.3, .35), ("chuff", 8.3, .25), ("ding", 10.38, .25),
    ("whoosh", 11.51, .3), ("bells", 11.6, .35),
    ("whoosh", 13.14, .3), ("sad", 14.5, .4),
    ("whoosh", 16.07, .3), ("drumroll", 16.2, .3),
    ("impact", 18.05, .3), ("pop", 18.2, .3), ("pop", 19.75, .3),
    ("whoosh", 20.85, .3), ("tick", 21.0, .3), ("ding", 21.8, .25),
]
vin, vout = sys.argv[1], sys.argv[2]
args = ["ffmpeg", "-v", "error", "-y", "-i", vin, "-i", os.path.join(D, "voice35.wav"), "-i", os.path.join(D, "r35/music.wav")]
for f, _, _ in EV: args += ["-i", X(f)]
fc = ["[1:a]aresample=44100,volume=1.0[v]", "[2:a]volume=0.42,afade=t=out:st=23.0:d=1.2[m]"]
labs = ["[v]", "[m]"]
for i, (f, t, vol) in enumerate(EV):
    ms = int(t * 1000)
    fc.append(f"[{i + 3}:a]aresample=44100,volume={vol},adelay={ms}|{ms}[e{i}]"); labs.append(f"[e{i}]")
fc.append("".join(labs) + f"amix=inputs={len(labs)}:duration=longest:normalize=0,alimiter=limit=0.95[a]")
args += ["-filter_complex", ";".join(fc), "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", vout]
subprocess.run(args, check=True)
print("ok", vout)

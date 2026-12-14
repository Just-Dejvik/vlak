# Smíchá hlas + hudbu (španělská kytara) + zvukové efekty pro díl 31 a vloží je do videa.
# python3 mix27.py VIDEO_IN VIDEO_OUT
import subprocess, sys, os
D = os.path.dirname(os.path.abspath(__file__))
X = lambda n: os.path.join(D, "sfx33", n + ".wav")
# díl 33
EV = [
    ("hit", 0.0, .25), ("pop", .25, .25), ("pop", .55, .25), ("pop", .85, .25), ("pop", 1.15, .25), ("pop", 1.45, .25), ("pop", 1.75, .25),
    ("ding", 2.95, .22), ("ding", 3.12, .22), ("ding", 3.29, .22), ("ding", 3.46, .22), ("ding", 3.63, .22), ("ding", 3.8, .25), ("tada", 3.85, .3),
    ("whoosh", 4.6, .3), ("roar", 6.45, .6), ("impact", 6.45, .35),
    ("whoosh", 7.48, .3), ("pop", 7.6, .25), ("whoosh", 9.05, .35), ("cheer", 9.15, .25),
    ("whoosh", 10.68, .3), ("shine", 10.8, .3), ("pop", 11.0, .22),
    ("whoosh", 13.0, .3), ("crystal", 13.1, .35), ("bells", 13.1, .4),
    ("whoosh", 15.44, .3), ("clank", 15.6, .5), ("whoosh", 16.65, .3), ("clank", 16.9, .45),
    ("whoosh", 18.35, .3), ("pop", 18.5, .3), ("shine", 18.6, .3), ("ding", 20.0, .2),
    ("whoosh", 21.69, .3), ("pop", 21.85, .3), ("type", 22.23, .45), ("whoosh", 23.6, .25), ("pop", 23.7, .25),
    ("whoosh", 25.0, .3), ("tada", 25.1, .35), ("firework", 25.18, .3), ("firework", 25.58, .3), ("firework", 26.03, .3), ("firework", 26.73, .25), ("cheer", 25.3, .22),
]
vin, vout = sys.argv[1], sys.argv[2]
args = ["ffmpeg", "-v", "error", "-y", "-i", vin, "-i", os.path.join(D, "voice33.wav"), "-i", os.path.join(D, "r33/music.wav")]
for f, _, _ in EV: args += ["-i", X(f)]
fc = ["[1:a]aresample=44100,volume=1.0[v]", "[2:a]volume=0.42,afade=t=out:st=26.6:d=1.3[m]"]
labs = ["[v]", "[m]"]
for i, (f, t, vol) in enumerate(EV):
    ms = int(t * 1000)
    fc.append(f"[{i + 3}:a]aresample=44100,volume={vol},adelay={ms}|{ms}[e{i}]"); labs.append(f"[e{i}]")
fc.append("".join(labs) + f"amix=inputs={len(labs)}:duration=longest:normalize=0,alimiter=limit=0.95[a]")
args += ["-filter_complex", ";".join(fc), "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", vout]
subprocess.run(args, check=True)
print("ok", vout)

# Smíchá hlas + hudbu (španělská kytara) + zvukové efekty pro díl 31 a vloží je do videa.
# python3 mix27.py VIDEO_IN VIDEO_OUT
import subprocess, sys, os
D = os.path.dirname(os.path.abspath(__file__))
X = lambda n: os.path.join(D, "sfx34", n + ".wav")
# díl 33
EV = [
    ("count", 0.0, .3), ("tada", 1.0, .35), ("firework", 1.0, .3), ("firework", 1.2, .3), ("firework", 1.45, .3), ("cheer", 1.1, .25),
    ("impact", 2.05, .4), ("firework", 2.3, .22), ("firework", 2.7, .22),
    ("whoosh", 4.22, .3), ("riser", 4.3, .18), ("chuff", 4.3, .35), ("horn", 6.17, .55), ("steam", 6.17, .25), ("impact", 6.11, .3),
    ("whoosh", 7.0, .28), ("clank", 7.15, .3), ("whoosh", 8.22, .28), ("shine", 8.3, .3), ("whoosh", 9.54, .28), ("bell", 9.6, .45),
    ("horn", 10.61, .5), ("steam", 10.61, .25), ("whoosh", 11.47, .28), ("pop", 12.24, .25), ("horn", 12.39, .45),
    ("whoosh", 13.18, .4), ("train", 13.3, .3), ("whoosh", 14.6, .35),
    ("whoosh", 16.26, .3), ("pop", 16.42, .3), ("ding", 18.7, .25), ("shine", 18.75, .3),
    ("whoosh", 21.13, .3), ("pop", 21.27, .3), ("pop", 22.07, .2), ("pop", 22.25, .2), ("pop", 22.43, .2), ("pop", 22.61, .2),
    ("whoosh", 24.1, .3), ("horn", 24.3, .5), ("tada", 24.5, .35), ("firework", 24.45, .3), ("firework", 24.75, .3), ("firework", 25.1, .3), ("firework", 25.55, .3), ("cheer", 24.6, .25),
]
vin, vout = sys.argv[1], sys.argv[2]
args = ["ffmpeg", "-v", "error", "-y", "-i", vin, "-i", os.path.join(D, "voice34.wav"), "-i", os.path.join(D, "r34/music.wav")]
for f, _, _ in EV: args += ["-i", X(f)]
fc = ["[1:a]aresample=44100,volume=1.0[v]", "[2:a]volume=0.42,afade=t=out:st=25.6:d=1.3[m]"]
labs = ["[v]", "[m]"]
for i, (f, t, vol) in enumerate(EV):
    ms = int(t * 1000)
    fc.append(f"[{i + 3}:a]aresample=44100,volume={vol},adelay={ms}|{ms}[e{i}]"); labs.append(f"[e{i}]")
fc.append("".join(labs) + f"amix=inputs={len(labs)}:duration=longest:normalize=0,alimiter=limit=0.95[a]")
args += ["-filter_complex", ";".join(fc), "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", vout]
subprocess.run(args, check=True)
print("ok", vout)

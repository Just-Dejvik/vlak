# Smíchá hlas + hudbu + zvukové efekty pro díl 25 a vloží je do videa.
# python3 mix23.py VIDEO_IN VIDEO_OUT
import subprocess, sys, os
D = os.path.dirname(os.path.abspath(__file__))
X = lambda n: os.path.join(D, "sfx25", n + ".wav")
EV = [
    ("whoosh", 0.0, .35), ("train", 0.05, .3), ("vineboom", 1.96, .9), ("whoosh", 2.9, .3), ("whoosh", 3.85, .4),
    ("hit", 4.85, .4), ("crickets", 5.0, .55),
    ("whoosh", 10.95, .4), ("pop", 11.18, .45), ("whoosh", 12.03, .35), ("ding", 12.65, .35),
    ("whoosh", 16.78, .4), ("pop", 17.01, .45), ("whoosh", 17.86, .35), ("ding", 18.46, .35),
    ("whoosh", 22.5, .4), ("pop", 22.87, .4), ("whoosh", 25.42, .35), ("tada", 25.55, .6), ("firework", 25.62, .35), ("firework", 25.97, .35), ("pop", 26.87, .45), ("cheer", 26.9, .3),
    ("whoosh", 28.25, .4), ("pop", 29.97, .45), ("firework", 30.12, .35), ("firework", 30.82, .35), ("firework", 31.62, .3), ("ding", 33.03, .35),
]
vin, vout = sys.argv[1], sys.argv[2]
args = ["ffmpeg", "-v", "error", "-y", "-i", vin, "-i", os.path.join(D, "voice25.mp3"), "-i", os.path.join(D, "music25.wav")]
for f, _, _ in EV: args += ["-i", X(f)]
fc = ["[1:a]aresample=44100,volume=1.0[v]", "[2:a]volume='if(between(t,4.8,7.4),0.06,0.5)':eval=frame[m]"]
labs = ["[v]", "[m]"]
for i, (f, t, vol) in enumerate(EV):
    ms = int(t * 1000)
    fc.append(f"[{i + 3}:a]volume={vol},adelay={ms}|{ms}[e{i}]"); labs.append(f"[e{i}]")
fc.append("".join(labs) + f"amix=inputs={len(labs)}:duration=first:normalize=0,alimiter=limit=0.95[a]")
# délku určuje hudba (pokrývá celé video); ořízne se na délku videa
args += ["-filter_complex", ";".join(fc).replace("duration=first", "duration=longest"), "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", vout]
subprocess.run(args, check=True)
print("ok", vout)

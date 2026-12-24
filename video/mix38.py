# Zvuk pro díl 38. python3 mix38.py VIDEO_IN VIDEO_OUT
import subprocess, sys, os
D = os.path.dirname(os.path.abspath(__file__))
def X(n):
    p = os.path.join(D, "sfx36", n+".wav"); return p if os.path.exists(p) else os.path.join(D, "sfx35", n+".wav")
EV = [("train", 0, .16), ("horn", .05, .2), ("chuff", .1, .16), ("pop", .42, .24), ("pop", .95, .24), ("pop", 1.5, .24), ("whoosh", 2.78, .2), ("bells", 2.95, .2), ("train", 2.9, .13), ("pop", 4.35, .22), ("cheer", 4.1, .1),
      ("whoosh", 5.02, .2), ("riser", 5.1, .12), ("shine", 6.05, .22), ("flapA", 7.25, .24), ("flapA", 7.87, .26), ("flapA", 8.45, .26), ("whoosh", 8.83, .16), ("bells", 8.95, .26),
      ("tick", 10.63, .26), ("tick", 10.81, .26), ("tick", 10.97, .26), ("tick", 11.15, .26), ("tick", 11.37, .26), ("flapB", 11.95, .24), ("ding", 12.3, .28), ("hit", 12.18, .16), ("hit", 12.28, .16), ("hit", 12.38, .16), ("cheer", 12.35, .14),
      ("whoosh", 13.88, .24), ("hit", 14.18, .34), ("impact", 14.24, .2), ("pop", 14.35, .2), ("impact", 14.95, .12), ("cheer", 14.8, .08),
      ("bell", 15.8, .3), ("firework", 15.8, .2), ("firework", 16.02, .17), ("firework", 16.28, .2), ("firework", 16.5, .15), ("firework", 16.68, .15), ("firework", 16.88, .15), ("cheer", 15.95, .13),
      ("whoosh", 18.2, .22), ("clank", 18.55, .3), ("sad", 18.75, .16), ("pop", 20.74, .32), ("ding", 21.78, .26)]
EV += [("tick", 19.4+i*.075, .24) for i in range(11)] + [("pop", 22.02+i*.1, .2) for i in range(6)] + [("bells", 22.5, .24), ("horn", 22.75, .1)]
vin, vout = sys.argv[1:3]
a = ["ffmpeg", "-v", "error", "-y", "-i", vin, "-i", D+"/voice38.wav", "-i", D+"/r38/music.wav"]
for f, _, _ in EV: a += ["-i", X(f)]
fc = ["[1:a]aresample=44100,asplit=2[v][k]", "[2:a]aresample=44100,volume=0.5[m0]", "[m0][k]sidechaincompress=threshold=0.05:ratio=3:attack=15:release=260[m]"]; L = ["[v]", "[m]"]
for i, (f, t, g) in enumerate(EV):
    ms = int(t*1000); fc.append(f"[{i+3}:a]aresample=44100,volume={g},adelay={ms}|{ms}[e{i}]"); L.append(f"[e{i}]")
fc.append("".join(L)+f"amix=inputs={len(L)}:duration=longest:normalize=0,loudnorm=I=-15:TP=-1.5:LRA=9,aresample=44100,afade=t=out:st=22.8:d=0.6[a]")
subprocess.run(a+["-filter_complex", ";".join(fc), "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", "23.4", vout], check=True)

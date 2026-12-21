# Zvuk pro díl 36. python3 mix36.py VIDEO_IN VIDEO_OUT
import subprocess, sys, os
D = os.path.dirname(os.path.abspath(__file__))
def X(n):
    p = os.path.join(D, "sfx36", n+".wav"); return p if os.path.exists(p) else os.path.join(D, "sfx35", n+".wav")
EV = [("bells", 0, .3), ("train", 0, .16), ("whoosh", 2.76, .26), ("train", 2.85, .4), ("wind", 3.0, .2), ("hoof", 4.55, .75), ("bells", 4.55, .22),
      ("whoosh", 5.4, .22), ("tick", 5.75, .22), ("tick", 5.95, .22), ("tick", 6.15, .22), ("tick", 6.35, .22), ("shine", 5.7, .2), ("horn", 7.25, .3), ("steam", 7.3, .2),
      ("flapA", 8.5, .4), ("flapA", 9.45, .38), ("flapA", 10.22, .5), ("impact", 10.6, .16), ("flapA", 11.28, .42), ("flapB", 12.28, .4), ("flapB", 12.5, .4), ("flapA", 12.7, .4),
      ("whoosh", 13.95, .22), ("chuff", 14.05, .28), ("steam", 15.55, .3), ("bell", 15.95, .28), ("bells", 16.2, .3)]
vin, vout = sys.argv[1:3]
a = ["ffmpeg", "-v", "error", "-y", "-i", vin, "-i", D+"/voice36.wav", "-i", D+"/r36/music.wav"]
for f, _, _ in EV: a += ["-i", X(f)]
fc = ["[1:a]aresample=44100,asplit=2[v][k]", "[2:a]aresample=44100,volume=0.5[m0]", "[m0][k]sidechaincompress=threshold=0.05:ratio=3:attack=15:release=260[m]"]; L = ["[v]", "[m]"]
for i, (f, t, g) in enumerate(EV):
    ms = int(t*1000); fc.append(f"[{i+3}:a]aresample=44100,volume={g},adelay={ms}|{ms}[e{i}]"); L.append(f"[e{i}]")
fc.append("".join(L)+f"amix=inputs={len(L)}:duration=longest:normalize=0,loudnorm=I=-15:TP=-1.5:LRA=9,aresample=44100,afade=t=out:st=17.0:d=0.7[a]")
subprocess.run(a+["-filter_complex", ";".join(fc), "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", "17.7", vout], check=True)

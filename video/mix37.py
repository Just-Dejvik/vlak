# Zvuk pro díl 37. python3 mix37.py VIDEO_IN VIDEO_OUT
import subprocess, sys, os
D = os.path.dirname(os.path.abspath(__file__))
def X(n):
    p = os.path.join(D, "sfx36", n+".wav"); return p if os.path.exists(p) else os.path.join(D, "sfx35", n+".wav")
EV = [("bells", 0, .22)]
EV += [("pop", max(0, -.05+2.75*((i-2)/23)**.82), .2 if i < 16 else .15) for i in range(3, 26)]
EV += [("impact", .02, .12), ("whoosh", 3.27, .24), ("crack", 3.42, .2), ("flapB", 3.88, .3), ("ding", 4.05, .3),
      ("whoosh", 5.0, .2), ("flapA", 5.7, .25), ("flapA", 6.2, .26), ("flapA", 6.65, .3), ("flapA", 8.25, .27), ("ding", 8.62, .28),
      ("bells", 9.15, .25), ("pop", 9.57, .3), ("pop", 9.87, .3), ("pop", 10.17, .3), ("pop", 10.47, .3), ("tick", 9.59, .3), ("tick", 9.89, .3), ("tick", 10.19, .3), ("tick", 10.49, .3),
      ("whoosh", 11.25, .25), ("hit", 11.68, .3), ("train", 12.1, .24), ("chuff", 12.2, .22), ("whoosh", 12.12, .2), ("sad", 12.95, .22)]
EV += [("pop", 13.92+i*.082, .1) for i in range(22)]
EV += [("whoosh", 15.65, .3), ("impact", 16.05, .15)] + [("pop", 16.4+i*.105, .34) for i in range(6)]
EV += [("whoosh", 17.4, .2)] + [("tick", 17.55+i*.12, .24) for i in range(14)] + [("bell", 19.3, .3), ("steam", 19.4, .15), ("horn", 18.95, .16)]
vin, vout = sys.argv[1:3]
a = ["ffmpeg", "-v", "error", "-y", "-i", vin, "-i", D+"/voice37.wav", "-i", D+"/r37/music.wav"]
for f, _, _ in EV: a += ["-i", X(f)]
fc = ["[1:a]aresample=44100,asplit=2[v][k]", "[2:a]aresample=44100,volume=0.5[m0]", "[m0][k]sidechaincompress=threshold=0.05:ratio=3:attack=15:release=260[m]"]; L = ["[v]", "[m]"]
for i, (f, t, g) in enumerate(EV):
    ms = int(t*1000); fc.append(f"[{i+3}:a]aresample=44100,volume={g},adelay={ms}|{ms}[e{i}]"); L.append(f"[e{i}]")
fc.append("".join(L)+f"amix=inputs={len(L)}:duration=longest:normalize=0,loudnorm=I=-15:TP=-1.5:LRA=9,aresample=44100,afade=t=out:st=19.5:d=0.7[a]")
subprocess.run(a+["-filter_complex", ";".join(fc), "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", "20.2", vout], check=True)

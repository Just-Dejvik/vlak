# Díl 37: sestřih + vyskakující titulky. python3 assemble36.py OUT.mp4 [čas čas …] (s časy jen náhledy do r37/chk_*.jpg)
import sys, os, json, subprocess, cv2, numpy as np, caps
D = os.path.dirname(os.path.abspath(__file__)); FPS = 30
CUT = [("tr", 0), ("hlas", 3.3), ("vim", 5.05), ("lidi", 9.15), ("kom", 10.9), ("praha", 12.15), ("sam", 13.7), ("sous", 16.3), ("hod", 17.45)]; END = 20.2
CY = {"tr": 1440, "hlas": 1440, "vim": 1440, "lidi": 1570, "kom": 1235, "praha": 1560, "sam": 1570, "sous": 1580, "hod": 1580}
# [začátek, text]; konec = další kus, nebo OFF u konce věty
T = [[(-.3, "tenhle"), (.32, "člověk"), (.82, "napsal"), (1.14, "třebíč"), (1.69, "dvacet"), (2.34, "šestkrát")], [(3.4, "a má z toho"), (3.92, "jeden hlas")], [(5.19, "další"), (5.58, "napsal"), (6.02, "osmdesát"), (6.69, "osmkrát"), (7.34, "vimperk")], [(8.34, "taky jeden")], [(9.29, "santa totiž"), (9.9, "počítá"), (10.42, "lidi")], [(11.01, "ne komentáře")], [(12.31, "a zatím"), (12.81, "jede"), (13.02, "do prahy")], [(13.83, "jestli ho"), (14.16, "chceš"), (14.42, "u vás")], [(15.07, "nepiš to"), (15.54, "stokrát")], [(16.42, "sežeň"), (16.76, "sousedy")], [(17.56, "hlasuje se"), (18.1, "jenom"), (18.52, "do dneška"), (18.98, "do večera")]]
OFF = [3.2, 4.95, 8.15, 9.08, 10.85, 12.08, 13.65, 14.75, 16.25, 17.4, 19.8]
C = []
for row, off in zip(T, OFF):
    for j, (t, k) in enumerate(row): C.append((t-.04, row[j+1][0]-.04 if j+1 < len(row) else off, caps.make(k, 138)))
def cap_at(t): return next(((t-a, im) for a, b, im in C if a <= t < b), None)
def main():
    out = sys.argv[1]; pv = [float(x) for x in sys.argv[2:]]; N = round(END*FPS); cs = [round(t*FPS) for _, t in CUT]+[N]
    if not pv: ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", "30", "-i", "-", "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-vf", "scale=out_color_matrix=bt709", out], stdin=subprocess.PIPE)
    want = {round(t*FPS) for t in pv}
    for s, (n, _) in enumerate(CUT):
        v = cv2.VideoCapture(f"{D}/clips/r37_{n}.mp4"); last = None
        for f in range(cs[s], cs[s+1]):
            ok, fr = v.read(); fr = fr if ok else last.copy(); last = fr.copy()
            if pv and f not in want: continue
            c = cap_at(f/FPS)
            if c: caps.draw(fr, c[1], c[0], CY.get(n, 1400))
            if pv: cv2.imwrite(f"{D}/r37/chk_{f:04d}.jpg", fr)
            else: ff.stdin.write(fr.tobytes())
    if not pv: ff.stdin.close(); assert ff.wait() == 0
main()

# Díl 36: sestřih + vyskakující titulky. python3 assemble36.py OUT.mp4 [čas čas …] (s časy jen náhledy do r36/chk_*.jpg)
import sys, os, json, subprocess, cv2, numpy as np, caps
D = os.path.dirname(os.path.abspath(__file__)); FPS = 30
CUT = [("santa", 0), ("pass", 2.8), ("deer", 4.55), ("lights", 5.45), ("front", 7.23), ("b1", 8.5), ("b2", 11.28), ("stop", 14.0)]; END = 17.7
CY = {"b1": 1430, "b2": 1430}
W = json.load(open(f"{D}/r36/words.json"))
G = ["santa|letos|zastaví|jenom|v jednom|městě", "a tvoje|to nejspíš|nebude", "utekli|mu sobi", "tak jsme|mu ozdobili|celej vlak", "a veze|ho s náma", "jestli|nic|neuděláš", "vyhraje|zase|praha", "napiš|svoje|město", "než tě|přehlasujou|sousedi", "na štědrej|den", "tam|vlak|fakt|zastaví"]
OFF = [2.6, 4.32, 5.48, 7.24, 8.35, 9.68, 11.2, 12.3, 13.95, 15.02, 17.2]
C = []; i = 0; W = [[t, "den"] if w == "Štědrej" else ([t, "Na štědrej"] if w == "Na" else [t, w]) for t, w in W]
for g, off in zip(G, OFF):
    row = []
    for k in g.split("|"):
        n = 1 if k == "na štědrej" else len(k.split()); assert W[i][1].lower().split()[0] == k.split()[0], (W[i], k); row.append([W[i][0], k]); i += n
    for j, (t, k) in enumerate(row): C.append((max(0, t-.04), row[j+1][0]-.04 if j+1 < len(row) else off, caps.make(k, 138)))
def cap_at(t): return next(((t-a, im) for a, b, im in C if a <= t < b), None)
def main():
    out = sys.argv[1]; pv = [float(x) for x in sys.argv[2:]]; N = round(END*FPS); cs = [round(t*FPS) for _, t in CUT]+[N]
    if not pv: ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", "30", "-i", "-", "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-vf", "scale=out_color_matrix=bt709", out], stdin=subprocess.PIPE)
    want = {round(t*FPS) for t in pv}
    for s, (n, _) in enumerate(CUT):
        v = cv2.VideoCapture(f"{D}/clips/r36_{n}.mp4"); last = None
        for f in range(cs[s], cs[s+1]):
            ok, fr = v.read(); fr = fr if ok else last.copy(); last = fr.copy()
            if pv and f not in want: continue
            c = cap_at(f/FPS)
            if c: caps.draw(fr, c[1], c[0], CY.get(n, 1400))
            if pv: cv2.imwrite(f"{D}/r36/chk_{f:04d}.jpg", fr)
            else: ff.stdin.write(fr.tobytes())
    if not pv: ff.stdin.close(); assert ff.wait() == 0
main()

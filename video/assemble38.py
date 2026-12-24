# Díl 38: sestřih + vyskakující titulky. python3 assemble36.py OUT.mp4 [čas čas …] (s časy jen náhledy do r38/chk_*.jpg)
import sys, os, json, subprocess, cv2, numpy as np, caps
D = os.path.dirname(os.path.abspath(__file__)); FPS = 30
CUT = [("ridi", 0), ("vagon", 2.85), ("tisice", 5.1), ("mesta", 7.15), ("santa", 8.9), ("pretah", 10.45), ("david", 12.9), ("silvestr", 15.3), ("nesmi", 17.25), ("napis", 19.2), ("hlas", 20.6)]; END = 23.4
CY = {"ridi": 1590, "vagon": 330, "tisice": 1400, "mesta": 1460, "santa": 1500, "pretah": 782, "david": 1560, "silvestr": 1600, "nesmi": 1590, "napis": 1590, "hlas": 1590}
T = [[(-.3, "tenhle vlak"), (.84, "řídí"), (1.26, "cizí lidi"), (1.9, "z internetu")], [(3.03, "každej"), (3.39, "vagon"), (3.86, "je jeden"), (4.39, "člověk")], [(5.28, "a už jich"), (5.69, "je přes"), (6.07, "tři tisíce")], [(7.32, "o vánocích"), (7.92, "vybírali"), (8.38, "jedno"), (8.72, "město")], [(9.22, "kde"), (9.43, "zastaví"), (9.86, "santa")], [(10.68, "praha"), (11.06, "porazila"), (11.56, "brno"), (11.93, "o dva"), (12.28, "hlasy")], [(13.02, "a hrádek"), (13.54, "u rokycan"), (14.15, "porazil"), (14.62, "plzeň")], [(15.5, "na silvestra"), (16.18, "zastavíme"), (16.74, "znova")], [(17.42, "a praha"), (17.96, "už hrát"), (18.57, "nesmí")], [(19.42, "napiš"), (19.76, "svoje"), (20.0, "město")], [(20.76, "jeden"), (21.06, "člověk")], [(21.8, "jeden"), (22.16, "hlas")]]
OFF = [2.72, 5.02, 7.1, 9.12, 10.42, 12.86, 15.2, 17.2, 19.15, 20.55, 21.7, 23.1]
C = []
for row, off in zip(T, OFF):
    for j, (t, k) in enumerate(row): C.append((t-.04, row[j+1][0]-.04 if j+1 < len(row) else off, caps.make(k, 138)))
def cap_at(t): return next(((t-a, im) for a, b, im in C if a <= t < b), None)
def main():
    out = sys.argv[1]; pv = [float(x) for x in sys.argv[2:]]; N = round(END*FPS); cs = [round(t*FPS) for _, t in CUT]+[N]
    if not pv: ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", "30", "-i", "-", "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-vf", "scale=out_color_matrix=bt709", out], stdin=subprocess.PIPE)
    want = {round(t*FPS) for t in pv}
    for s, (n, _) in enumerate(CUT):
        v = cv2.VideoCapture(f"{D}/clips/r38_{n}.mp4"); last = None
        for f in range(cs[s], cs[s+1]):
            ok, fr = v.read(); fr = fr if ok else last.copy(); last = fr.copy()
            if pv and f not in want: continue
            c = cap_at(f/FPS)
            if c: caps.draw(fr, c[1], c[0], CY.get(n, 1400))
            if pv: cv2.imwrite(f"{D}/r38/chk_{f:04d}.jpg", fr)
            else: ff.stdin.write(fr.tobytes())
    if not pv: ff.stdin.close(); assert ff.wait() == 0
main()

# Díl 30 – střih podle hlasu s novými titulky: výš (střed ~1300 px, mimo spodní lištu Instagramu),
# v tmavé zaoblené bublině se stínem, klíčová slova žlutě, jemné objevení (fade + posun nahoru).
# python3 assemble27.py VOICE OUT "0,1.27,…"   (začátky vět v sekundách)
import json, os, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = os.path.dirname(os.path.abspath(__file__))
VOICE, OUT = sys.argv[1], sys.argv[2]
MANUAL = [float(x) for x in sys.argv[3].split(",")]
FPS = 30
CAP_Y = 1170          # horní hrana 260px plátna titulku → bublina kolem y≈1300
NB = " "         # nezlomitelná mezera (čísla drží pohromadě)

# (záběr, délka klipu, [(mluvený text, titulek – *zvýraznění*)])
PLAN = [
    ("b1_clear", 4.0, [("Ty vole!", "*Ty vole!*"), ("Za jediný den jste celou lavinu odkopali!", "Za jediný den | jste celou lavinu | *odkopali!*")]),
    ("b2_stats", 5.4, [("Milion lopat za dvanáct hodin a dvacet minut.", f"*Milion lopat* | za *12{NB}hodin a 20{NB}minut.*"), ("Kopalo vás tři sta čtrnáct.", f"Kopalo vás *314.*")]),
    ("b3_top", 9.65, [("Nejvíc lopat odházel Vašek Havlín, přes sto osm tisíc!", f"Nejvíc lopat odházel | *@_vasek.havlin_,* | přes *108{NB}000!*"),
                      ("Hned za ním Jirka Vytiska,", "Hned za ním | *@vytiska.jirka,*"), ("pak Rider,", "pak *@riderkoosam2013,*"), ("Pivo šest šest šest", "*@_pivo_666*"), ("a Grobárček.", "a *@grobarcek.*")]),
    ("b4_reward", 5.05, [("Těchto pět dostává odznak Horský záchranář, lyže a vlajku na vagón.", "Těchto pět dostává | odznak *Horský záchranář,* | lyže a vlajku | *na vagón.*")]),
    ("b5_new", 3.6, [("A během laviny k nám nastoupilo dalších sto šedesát lidí.", f"A během laviny | k nám nastoupilo | dalších *160{NB}lidí.*")]),
    ("b6_map", 5.7, [("Vlak je volný a už jsme projeli Marseille!", "Vlak je volný | a už jsme projeli | *Marseille!*"), ("Do Barcelony zbývá tři sta sedmdesát kilometrů.", f"Do Barcelony zbývá | *370{NB}km.*")]),
    ("b7_gold", 4.45, [("A do jubilejního zlatého vagónu chybí už jen osmdesát sedm lidí!", f"A do jubilejního | *zlatého vagónu* | chybí už jen | *87{NB}lidí!*")]),
    ("b8_end", 4.5, [("Dej follow a nastup,", "Dej *follow* a nastup,"), ("odkaz na web je v biu!", "odkaz na web | je *v biu!*")]),
]

def run(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True)

dur = float(run(f'ffprobe -v error -show_entries format=duration -of csv=p=0 "{VOICE}"').stdout.strip())
log = run(f'ffmpeg -hide_banner -i "{VOICE}" -af silencedetect=noise=-36dB:d=0.09 -f null -').stderr
starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", log)]
ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
sil = list(zip(starts, ends + [dur] * (len(starts) - len(ends))))
speech1 = sil[-1][0] if sil and sil[-1][1] >= dur - 0.05 else dur
gaps = [(a, b) for a, b in sil if b < speech1 - 0.05]

sentences = [s for _, _, ss in PLAN for s in ss]
sent_start = MANUAL
sent_end = []
for k in range(len(sentences)):
    nxt = sent_start[k + 1] if k + 1 < len(sentences) else speech1
    pre = [a for a, b in gaps if sent_start[k] + .4 < a < nxt]
    sent_end.append(max(pre) + .12 if pre else nxt)
sent_end[-1] = max(sent_end[-1], speech1 - .05)
bounds, k = [0.0], 0
for _, _, ss in PLAN:
    k += len(ss)
    bounds.append(sent_start[k] if k < len(sentences) else dur + 1.5)
total = bounds[-1]

# ---------- titulky ----------
font = ImageFont.truetype(f"{ROOT}/fonts/is.ttf", 66)
try: font.set_variation_by_axes([100, 800])
except Exception: pass
WHITE, YEL = (255, 255, 255, 255), (255, 210, 63, 255)
BOX = (14, 24, 36, 214)
PADX, PADY, LH, RAD, MAXW = 40, 24, 82, 32, 940

def toks(cap):
    """slova s příznakem zvýraznění (*…* může obepínat více slov)"""
    out, on = [], False
    for w in cap.split(" "):
        st = w.startswith("*"); w = w.lstrip("*")
        if st: on = True
        en = w.endswith("*") or w.endswith("*!") or w.endswith("*?") or w.endswith("*.")
        w2 = w.replace("*", "")
        out.append((w2, on))
        if en: on = False
    return out

def chunks_of(tk):
    if any(w == "|" for w, _ in tk):   # ruční rozdělení na kousky
        ch, cur = [], []
        for w, h in tk:
            if w == "|": ch.append(cur); cur = []
            else: cur.append((w, h))
        return ch + [cur]
    ch, cur = [], []
    for w, h in tk:
        cur.append((w, h))
        txt = " ".join(x for x, _ in cur)
        if len(cur) >= 4 or (len(txt) > 23 and len(cur) >= 2) or (w.endswith((",", "?", ".", "!")) and len(cur) >= 2):
            ch.append(cur); cur = []
    if cur:
        if ch and len(cur) == 1 and len(cur[0][0]) < 6: ch[-1] += cur
        else: ch.append(cur)
    return ch

def tw(s): return font.getlength(s)

def render(chunk, path):
    sp = tw(" ")
    # zalomení do max. 2 řádků
    lines, cur, cw = [], [], 0
    for w, h in chunk:
        wl = tw(w)
        if cur and cw + sp + wl > MAXW - 2 * PADX:
            lines.append(cur); cur, cw = [], 0
        cw += (sp if cur else 0) + wl; cur.append((w, h))
    lines.append(cur)
    widths = [sum(tw(w) for w, _ in ln) + sp * (len(ln) - 1) for ln in lines]
    bw = int(max(widths) + 2 * PADX); bh = int(LH * len(lines) + 2 * PADY)
    img = Image.new("RGBA", (1080, 260), (0, 0, 0, 0))
    x0 = (1080 - bw) // 2; y0 = (260 - bh) // 2
    sh = Image.new("RGBA", (1080, 260), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((x0, y0 + 8, x0 + bw, y0 + bh + 8), RAD, fill=(0, 0, 0, 110))
    img = Image.alpha_composite(img, sh.filter(ImageFilter.GaussianBlur(12)))
    dr = ImageDraw.Draw(img)
    dr.rounded_rectangle((x0, y0, x0 + bw, y0 + bh), RAD, fill=BOX)
    dr.rounded_rectangle((x0, y0, x0 + bw, y0 + bh), RAD, outline=(255, 255, 255, 40), width=2)
    asc, desc = font.getmetrics()
    for li, ln in enumerate(lines):
        x = (1080 - widths[li]) / 2
        y = y0 + PADY + li * LH + (LH - (asc + desc)) / 2
        for w, h in ln:
            dr.text((x, y), w, font=font, fill=YEL if h else WHITE)
            x += tw(w) + sp
    img.save(path)

os.makedirs(f"{ROOT}/caps", exist_ok=True)
for f in os.listdir(f"{ROOT}/caps"): os.remove(f"{ROOT}/caps/{f}")
caps, ci = [], 0
for k, (spoken, cap) in enumerate(sentences):
    ch = chunks_of(toks(cap))
    a, b = sent_start[k], sent_end[k]
    clen = sum(len(" ".join(w for w, _ in c)) + 2 for c in ch)
    t = a
    for c in ch:
        d = (b - a) * (len(" ".join(w for w, _ in c)) + 2) / clen
        p = f"{ROOT}/caps/{ci:03d}.png"; render(c, p)
        caps.append((p, t, t + d)); t += d; ci += 1

# ---------- složení ----------
inputs, fl = [], []
for i, (name, clip_len, _) in enumerate(PLAN):
    need = bounds[i + 1] - bounds[i]
    inputs.append(f'-i "{ROOT}/clips/{name}.mp4"')
    pad = max(0.0, need - clip_len + 0.1)
    fl.append(f"[{i}:v]tpad=stop_mode=clone:stop_duration={pad:.3f},trim=duration={need:.3f},setpts=PTS-STARTPTS,fps={FPS}[v{i}]")
n = len(PLAN)
fl.append("".join(f"[v{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0[base]")
last = "base"
for j, (p, a, b) in enumerate(caps):
    inputs.append(f'-loop 1 -framerate {FPS} -t {b - a:.3f} -i "{p}"')
    idx = n + j
    # objevení: průhlednost 0→1 a posun o 14 px nahoru za 0,12 s
    fl.append(f"[{idx}:v]format=rgba,fade=t=in:st=0:d=0.12:alpha=1,setpts=PTS-STARTPTS+{a:.3f}/TB[q{j}]")
    cy = CAP_Y
    fl.append(f"[{last}][q{j}]overlay=0:'{cy}+14*max(0,1-(t-{a:.3f})/0.12)':eof_action=pass:enable='between(t,{a:.3f},{b:.3f})'[c{j}]")
    last = f"c{j}"
with open(f"{ROOT}/filter.txt", "w") as fh: fh.write(";\n".join(fl))
cmd = (f'ffmpeg -y -loglevel error {" ".join(inputs)} -filter_complex_script {ROOT}/filter.txt '
       f'-map "[{last}]" -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -r {FPS} -movflags +faststart -t {total:.3f} "{OUT}"')
r = run(cmd)
print(r.stderr[-2000:])
print(json.dumps({"duration": round(total, 2), "ends": [round(x, 2) for x in sent_end], "shots": [round(x, 2) for x in bounds], "caps": len(caps)}, ensure_ascii=False))

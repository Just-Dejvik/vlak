# Díl 35: Vánoce, nebo zlato? Výhybka: vlevo poklad (celý vlak týden zlatý), vpravo Santa bez sobů. Scéna xmas.html.
# Začátky vět: 0, 2.07, 3.69, 6.70, 8.21, 11.55, 13.18, 16.11, 18.05, 19.75, 20.89, 21.75 | konec ≈ 22.78. Bez emoji.
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film, film2, film3, film4, film13
from playwright.async_api import async_playwright

ROOT = os.path.dirname(os.path.abspath(__file__))
ov, T = film2.ov, film3.T
_XT = "window.XT={loco:%s,wag:[%s],gold:%s};" % (open(f"{ROOT}/data/xtrain/loco.json").read(), ",".join(open(f"{ROOT}/data/xtrain/wag{i}.json").read() for i in range(5)), open(f"{ROOT}/data/xtrain/gold.json").read())
film13.PAGE = open(f"{ROOT}/xmas.html", encoding="utf-8").read().replace("/*XTRAIN*/", _XT).encode()
EXTRA = r"""
.opt2{position:fixed;left:70px;right:70px;top:1340px;z-index:70;display:grid;grid-template-columns:1fr 1fr;gap:24px}
.opt2 div{font:900 88px/1 BS,sans-serif;text-transform:uppercase;text-align:center;color:#fff;border-radius:26px;padding:30px 0;box-shadow:0 10px 0 rgba(0,0,0,.25);transform:scale(0)}
.clk{position:fixed;left:50%;top:560px;z-index:70;transform:translateX(-50%) scale(0);background:rgba(20,26,34,.82);border:6px solid #ffd23f;border-radius:30px;padding:18px 40px;color:#fff;font:900 120px/1 BS,sans-serif;letter-spacing:.04em;font-variant-numeric:tabular-nums}
.clk small{display:block;font:700 30px/1 PM,monospace;letter-spacing:.16em;color:#ffd23f;text-align:center;margin-bottom:8px}
"""
LEN = {"v1a_santa": 2.07, "v1b_gold": 1.62, "v2_intro": 3.01, "v3_left": 1.51, "v4_goldtrain": 3.34, "v5_right": 1.63,
       "v6a_deer": 1.5, "v6b_sad": 1.43, "v7_both": 1.94, "v8_vote": 2.84, "v9_end": 3.8}
ORDER = list(LEN)

def clock(t_in, fast=True):
    html = '<div class="clk" id="ck"><small>Výhybka za</small><span id="ckt">24:00:00</span></div>'
    js = (film4.ease + "const a=t-%s;const e=document.getElementById('ck');e.style.transform=`translateX(-50%%) scale(${a<0?0:(a<.3?B(a/.3):1)})`;"
          "const s=Math.max(0,86400-Math.floor(Math.max(0,a)*%s));const h=String(Math.floor(s/3600)).padStart(2,'0'),m=String(Math.floor(s/60)%%60).padStart(2,'0'),ss=String(s%%60).padStart(2,'0');document.getElementById('ckt').textContent=h+':'+m+':'+ss;") % (t_in, 37 if fast else 1)
    return html, js

def opts(a0, b0):
    html = '<div class="opt2"><div id="oA" style="background:#c99a1e">Vlevo</div><div id="oB" style="background:#c4262e">Vpravo</div></div>'
    js = film4.ease + f"const a=t-{a0},b=t-{b0};document.getElementById('oA').style.transform=`scale(${{a<0?0:(a<.3?B(a/.3):1)}})`;document.getElementById('oB').style.transform=`scale(${{b<0?0:(b<.3?B(b/.3):1)}})`"
    return html, js

async def shot(pg, name):
    S = lambda n, **o: pg.evaluate("([n,o])=>SHOT(n,o)", [n, o])
    full = lambda h: pg.evaluate("h=>{const f=document.getElementById('full');f.style.display='block';f.style.zIndex='70';f.innerHTML=h}", h)
    await full(''); await pg.evaluate(film4.fx(""))
    cues = {}
    if name == "v1a_santa":      # Můžeme zachránit Vánoce…
        await S("g_santa2"); await pg.evaluate(ov('<div class="eb">Můžeme zachránit</div><div class="ttl huge"><y>Vánoce…</y></div>'))
    elif name == "v1b_gold":     # …nebo zbohatnout.
        await S("e_gold2"); await pg.evaluate(ov('<div class="eb">…nebo</div><div class="ttl huge"><y>zbohatnout</y></div>'))
    elif name == "v2_intro":     # Za dvacet čtyři hodin dojede vlak k výhybce.
        await S("a_intro"); h, js = clock(.15); await full(h); await pg.evaluate(film4.fx(js))
        await pg.evaluate(ov('<div class="eb">Za 24 hodin</div><div class="ttl">dojede vlak<br>k <y>výhybce</y></div>'))
    elif name == "v3_left":      # Vlevo je poklad.
        await S("d_gold"); await pg.evaluate(ov('<div class="eb">Vlevo je</div><div class="ttl huge"><y>poklad</y></div>'))
    elif name == "v4_goldtrain": # Když tam pojedeme, celej vlak bude tejden zlatej.
        await S("k_goldtrain"); await pg.evaluate(ov('<div class="eb">Když tam pojedeme</div><div class="ttl">celý vlak<br>bude <y>zlatý</y></div>'))
        cues = {T(2.17): ov('<div class="eb">Celý vlak</div><div class="ttl">na <y>týden</y><br>zlatý</div>')}
    elif name == "v5_right":     # Vpravo stojí Santa.
        await S("f_santa"); await pg.evaluate(ov('<div class="eb">Vpravo stojí</div><div class="ttl huge"><y>Santa</y></div>'))
    elif name == "v6a_deer":     # Utekli mu sobi…
        await S("h_deer"); await pg.evaluate(ov('<div class="eb">Utekli mu</div><div class="ttl huge"><y>sobi</y></div>'))
    elif name == "v6b_sad":      # …a bez nás Vánoce nebudou.
        await S("g_santa2"); await pg.evaluate(ov('<div class="eb">Bez nás</div><div class="ttl">Vánoce<br><y>nebudou</y></div>'))
    elif name == "v7_both":      # Pojedeme jen jednou cestou.
        await S("c_both"); await pg.evaluate(ov('<div class="eb">Pojedeme jen</div><div class="ttl">jednou<br><y>cestou</y></div>'))
    elif name == "v8_vote":      # Napiš do komentářů VLEVO, nebo VPRAVO.
        await S("i_lever"); h, js = opts(.15, 1.7); await full(h); await pg.evaluate(film4.fx(js))
        await pg.evaluate(ov('<div class="eb">Napiš do komentářů</div><div class="ttl"><y>Vlevo,</y><br>nebo vpravo?</div>'))
    elif name == "v9_end":       # Co vyhraje, to se fakt stane.
        await S("j_end"); h, js = clock(.2, fast=False); await full(h); await pg.evaluate(film4.fx(js))
        await pg.evaluate(ov('<div class="eb">Co vyhraje</div><div class="ttl">to se<br><y>fakt stane</y></div>'))
    await film.record(pg, name, LEN[name], cues=cues)

async def main():
    names = sys.argv[1:] or ORDER
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
        ctx, pg = await film13.mk(b)
        await pg.add_style_tag(content=EXTRA)
        for n in names: await shot(pg, n)
        await b.close()

if __name__ == "__main__":
    asyncio.run(main())

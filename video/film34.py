# Díl 34: Je nás 10 000! Upgrade: lokomotiva Gigant, houkačka, rychlejší web, cíl Barcelona.
# Začátky vět: 0, 1.97, 4.27, 6.11, 7.05, 8.26, 9.58, 10.49, 11.51, 13.21, 14.63, 16.30, 18.62, 21.17, 24.15 | konec ≈ 25.22. Bez emoji.
import asyncio, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film, film2, film3, film4, film5, film23, film30, film32
from playwright.async_api import async_playwright

ROOT = os.path.dirname(os.path.abspath(__file__))
ov, T, steps, fx, ease = film2.ov, film3.T, film3.steps, film4.fx, film4.ease
setfull, pop, fireworks = film5.setfull, film23.pop, film23.fireworks
REAL = json.load(open(os.path.join(ROOT, "data", "roster32.json")))
film30.REAL = REAL
film30.N = 3064

LEN = {"c1_10k": 4.27, "c2_reveal": 2.8, "c3_detail": 3.46, "c4_horn": 2.74, "c5_fast": 3.1, "c6_goal": 4.88, "c7_share": 3.0, "c8_end": 2.75}
ORDER = list(LEN)
LO = 2.4   # posun lokomotivy ve světě (LOCO_X na webu)
EXTRA = film32.EXTRA + r"""
.goal-chip,.stat.snd{display:none!important}
.stamp34{position:absolute;left:0;right:0;top:700px;text-align:center}
.stamp34 span{display:inline-block;padding:22px 60px;border:9px solid #ffd23f;border-radius:30px;color:#ffd23f;font:900 150px/1 BS,sans-serif;letter-spacing:.04em;background:rgba(15,16,19,.55);transform:scale(0) rotate(-8deg);box-shadow:0 20px 60px rgba(0,0,0,.4)}
.route34{position:absolute;left:60px;right:60px;top:560px;background:rgba(255,255,255,.95);border-radius:40px;padding:34px 40px 30px;box-shadow:0 22px 60px rgba(10,20,40,.35);transform:scale(0)}
.route34 .gk{font:700 30px/1 PM,monospace;letter-spacing:.14em;text-transform:uppercase;color:#6a7a86}
.route34 .gv{margin-top:10px;font:900 74px/1 BS,sans-serif;color:#13324a}.route34 .gv b{color:#e0702c}
.route34 .rbar{position:relative;margin:78px 6px 64px;height:16px;border-radius:12px;background:#e4e9ee}
.route34 .rbar i{position:absolute;left:0;top:0;bottom:0;border-radius:12px;background:linear-gradient(90deg,#ffb23f,#ff6a3d)}
.route34 .rdot{position:absolute;top:50%;width:26px;height:26px;margin:-13px 0 0 -13px;border-radius:50%;background:#fff;border:6px solid #13324a}
.route34 .rdot u{position:absolute;top:34px;left:50%;transform:translateX(-50%);text-decoration:none;font:700 26px/1 IS,sans-serif;color:#4a5a66;white-space:nowrap}
.route34 .rdot.end{width:40px;height:40px;margin:-20px 0 0 -20px;border-color:#e0702c}.route34 .rdot.end u{color:#e0702c;font-weight:800;font-size:30px;top:46px}
.route34 .rtr{position:absolute;top:-58px;width:84px;height:48px;margin-left:-42px}
.share34{position:absolute;left:90px;right:90px;top:600px;background:#fff;border-radius:40px;padding:34px;box-shadow:0 22px 60px rgba(10,20,40,.35);transform:scale(0);text-align:center}
.share34 .h{font:900 64px/1.05 BS,sans-serif;color:#13324a}
.share34 .l{display:inline-flex;align-items:center;gap:16px;margin-top:22px;background:#eef2f6;border-radius:999px;padding:18px 30px;font:700 38px/1 IS,sans-serif;color:#2f6f9f}
.share34 .av{display:flex;justify-content:center;gap:22px;margin-top:26px}
.share34 .av i{width:96px;height:96px;border-radius:50%;display:grid;place-items:center;color:#fff;font:900 46px/1 BS,sans-serif;font-style:normal;transform:scale(0);box-shadow:0 8px 20px rgba(0,0,0,.2)}
.tap34{position:absolute;width:150px;height:150px;margin:-75px 0 0 -75px;border-radius:50%;border:8px solid #fff;box-shadow:0 0 30px rgba(255,255,255,.7);opacity:0}
.big34{position:absolute;left:0;right:0;text-align:center;color:#ffd23f;font:900 260px/1 BS,sans-serif;text-shadow:0 12px 0 rgba(0,0,0,.25),0 24px 60px rgba(0,0,0,.4)}
.speed34{position:absolute;inset:0;overflow:hidden;opacity:0}
.speed34 b{position:absolute;height:5px;border-radius:5px;background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,.85))}
"""
TRAIN_SVG = '<svg class="rtr" id="trn" viewBox="0 0 84 48"><rect x="4" y="12" width="44" height="22" rx="6" fill="#17191d"/><rect x="40" y="4" width="22" height="30" rx="4" fill="#b3202a"/><rect x="58" y="16" width="20" height="18" rx="3" fill="#5d636b"/><circle cx="16" cy="38" r="7" fill="#b3202a"/><circle cx="34" cy="38" r="7" fill="#b3202a"/><circle cx="62" cy="38" r="7" fill="#b3202a"/><rect x="10" y="2" width="8" height="12" fill="#17191d"/></svg>'
STOPS = [("Praha", 0), ("Berlín", 904), ("Paříž", 2124), ("Barcelona", 3383)]

def path(keys):
    return film32.path(keys, "0")

async def page(b, n=0, z=.6):
    ctx, pg = await film30.site_mk(b, n=film30.N, alpine=True)
    await pg.add_style_tag(content=EXTRA)
    await pg.evaluate(f"()=>Game.jump({n},{z})"); await steps(pg, 200)
    await pg.evaluate(film32.CAM)
    await pg.evaluate("()=>{window.__T1={}}")
    return ctx, pg

def once(key, t, js):
    return "if(t>=%s&&!__T1['%s']){__T1['%s']=1;%s}" % (t, key, key, js)

async def shot(name, b):
    L = LEN[name]; cues = {}
    if name == "c1_10k":        # Je nás deset tisíc! Tak vlak dostal pořádnej upgrade.
        ctx, pg = await page(b)
        await setfull(pg, '<canvas id="fw" width="1080" height="1920"></canvas><div id="dim" style="position:absolute;inset:0;background:rgba(12,20,40,.35)"></div>'
                          '<div class="sub32" id="s0" style="top:640px">Je nás</div><div class="big34" id="n0" style="top:720px">0</div>'
                          '<div class="stamp34"><span id="st">UPGRADE</span></div>')
        K = path([(0, 29.8, 7.5, 22, 10.3, 3.3, 0), (4.27, 25.8, 6.5, 18.5, 10.8, 3.4, 0)])
        js = ("window.__cp=PATH(%s,t);const n=Math.round(9990+10*E(Math.min(1,t/1.0)));document.getElementById('n0').textContent=Math.floor(n/1000)+' '+String(n%%1000).padStart(3,'0');"
              "const a=t<1.97;for(const id of ['n0','s0'])document.getElementById(id).style.opacity=a?1:0;document.getElementById('dim').style.opacity=a?1:.25;"
              "{const e=document.getElementById('n0');e.style.transform=`scale(${t<1?.92+t*.08:(t<1.15?1+.1*Math.sin((t-1)/.15*Math.PI):1)})`}"
              "{const q=t-2.05;const e=document.getElementById('st');if(q>0){const k=q<.18?q/.18*1.25:(q<.3?1.25-(q-.18)/.12*.25:1);e.style.transform=`scale(${k}) rotate(-8deg)`}}") % K
        await pg.evaluate(fx(ease + js + fireworks([[1.0, 280, 520, 45], [1.2, 800, 440, 45], [1.45, 540, 330, 45], [2.3, 300, 380, 40], [2.7, 780, 360, 40]])))
        await pg.evaluate(ov(''))
        cues = {T(1.97): ov('<div class="eb">Vlak dostal</div><div class="ttl">pořádný<br><y>upgrade</y></div>')}
    elif name == "c2_reveal":   # Úplně nová lokomotiva. Gigant.
        ctx, pg = await page(b)
        K1 = path([(0, 25.5 + LO, 1.25, 3.6, 15.0 + LO, 3.25, 0), (1.84, 21.9 + LO, 1.55, 2.7, 15.4 + LO, 3.35, 0)])
        K2 = path([(0, 26 + LO, 3.4, 10.5, 9.5 + LO, 3.4, 0), (1.0, 24.5 + LO, 3.3, 9.6, 9.5 + LO, 3.4, 0)])
        js = "window.__cp=t<1.84?PATH(%s,t):PATH(%s,t-1.84);" % (K1, K2) + once("h", 1.9, "Game.toot()")
        await pg.evaluate(fx(ease + js))
        await pg.evaluate(ov('<div class="eb">Úplně nová</div><div class="ttl"><y>lokomotiva</y></div>'))
        cues = {T(1.84): ov('<div class="eb">Lokomotiva</div><div class="ttl"><y>Gigant</y></div>')}
    elif name == "c3_detail":   # Pět obřích kol, velkej reflektor, zvon…
        ctx, pg = await page(b)
        KW = path([(0, 10.6 + LO, 1.35, 5.2, 9.6 + LO, 1.15, 1.3), (1.21, 8.6 + LO, 1.35, 5.0, 7.8 + LO, 1.15, 1.3)])
        KL = path([(0, 19.2 + LO, 3.9, 2.9, 15.9 + LO, 3.6, 0), (1.32, 18.4 + LO, 3.75, 2.5, 15.9 + LO, 3.6, 0)])
        KB = path([(0, 14.6 + LO, 5.55, 2.2, 13.2 + LO, 5.45, 0), (.93, 14.3 + LO, 5.5, 1.95, 13.2 + LO, 5.45, 0)])
        js = "const sw=[0,1.21,2.53];let k=0;sw.forEach((s,i)=>{if(t>=s)k=i});const q=t-sw[k];window.__cp=[PATH(%s,q),PATH(%s,q),PATH(%s,q)][k];" % (KW, KL, KB)
        await pg.evaluate(fx(ease + js))
        await pg.evaluate(ov('<div class="eb">Pět obřích</div><div class="ttl"><y>kol</y></div>'))
        cues = {T(1.21): ov('<div class="eb">Velký</div><div class="ttl"><y>reflektor</y></div>'), T(2.53): ov('<div class="eb">a</div><div class="ttl"><y>zvon</y></div>')}
    elif name == "c4_horn":     # a houkačka. Klepni na ni a zatrub.
        ctx, pg = await page(b)
        await setfull(pg, '<div class="tap34" id="tp" style="left:540px;top:1000px"></div>')
        KH = path([(0, 7.3 + LO, 5.35, 2.4, 6.2 + LO, 5.45, 0), (1.02, 7.1 + LO, 5.4, 2.2, 6.2 + LO, 5.6, 0)])
        KW = path([(0, 23 + LO, 4.2, 13.5, 9 + LO, 3.2, 0), (1.72, 21.5 + LO, 4.0, 12.5, 9 + LO, 3.2, 0)])
        js = ("window.__cp=t<1.02?PATH(%s,t):PATH(%s,t-1.02);" % (KH, KW) + once("a", .12, "Game.toot()") + once("b", 1.9, "Game.toot()")
              + "{const q=t-1.75;const e=document.getElementById('tp');if(q>0&&q<.6){e.style.opacity=1-q/.6;e.style.transform=`scale(${.4+q*1.6})`}else e.style.opacity=0}")
        await pg.evaluate(fx(ease + js))
        await pg.evaluate(ov('<div class="eb">a</div><div class="ttl"><y>houkačka</y></div>'))
        cues = {T(1.02): ov('<div class="eb">Klepni na ni</div><div class="ttl">a <y>zatrub</y></div>')}
    elif name == "c5_fast":     # Celej web je rychlejší, takže už se nic neseká.
        ctx, pg = await page(b)
        streaks = "".join(f'<b style="top:{200 + i * 97 % 1500}px;width:{260 + (i * 53) % 300}px;left:{(i * 211) % 1080}px"></b>' for i in range(16))
        await setfull(pg, f'<div class="speed34" id="sp">{streaks}</div>')
        K = path([(0, 4, 4.2, 10.5, -8, 2.6, 0), (3.1, -150, 4.2, 10.5, -162, 2.6, 0)])
        js = ("window.__cp=PATH(%s,t);const sp=document.getElementById('sp');sp.style.opacity=Math.min(1,t/.3)*.8;[...sp.children].forEach((b,i)=>{const w=1080+600;b.style.transform=`translateX(${((i*211-t*2600)%%w+w)%%w-600}px)`})") % K
        await pg.evaluate(fx(ease + js))
        await pg.evaluate(ov('<div class="eb">Celý web je</div><div class="ttl"><y>rychlejší</y></div>'))
        cues = {T(1.42): ov('<div class="eb">takže už se</div><div class="ttl">nic<br><y>neseká</y></div>')}
    elif name == "c6_goal":     # A nahoře teď uvidíš další cíl. Už jen kousek a dojedeme do Barcelony.
        ctx, pg = await page(b)
        dots = "".join(f'<span class="rdot{" end" if km == 3383 else ""}" style="left:{km / 3383 * 100:.2f}%"><u>{nm}</u></span>' for nm, km in STOPS)
        await setfull(pg, f'<div class="route34" id="rt"><div class="gk">Další cíl</div><div class="gv"><b>Barcelona</b> · už jen kousek</div>'
                          f'<div class="rbar"><i id="bf"></i>{dots}{TRAIN_SVG}</div></div>')
        K = path([(0, 24.8, 9, 26, 4.8, 3, 0), (4.88, 16.8, 8.5, 25, -1.2, 3, 0)])
        js = ("window.__cp=PATH(%s,t);const p=(2600+564*E(Math.min(1,Math.max(0,(t-.4)/1.4))))/3383*100;document.getElementById('bf').style.width=p+'%%';document.getElementById('trn').style.left=p+'%%';"
              "{const e=document.querySelector('.rdot.end');const k=1+.18*Math.max(0,Math.sin((t-2.3)*7));e.style.transform=`scale(${t>2.3?k:1})`}") % K
        await pg.evaluate(fx(ease + js + pop("rt", .12, False)))
        await pg.evaluate(ov('<div class="eb">Nahoře uvidíš</div><div class="ttl">další<br><y>cíl</y></div>'))
        cues = {T(2.32): ov('<div class="eb">Už jen kousek a</div><div class="ttl">dojedeme do<br><y>Barcelony</y></div>')}
    elif name == "c7_share":    # Tak pošli vlak kamarádům a dojedeme tam spolu.
        ctx, pg = await page(b, 0, .9)
        av = "".join(f'<i id="a{i}" style="background:{c}">{l}</i>' for i, (c, l) in enumerate([("#2f6f9f", "M"), ("#e0702c", "K"), ("#2fae5a", "J"), ("#b3202a", "T")]))
        await setfull(pg, '<div class="share34" id="sh"><div class="h">Pošli vlak<br>kamarádům</div><div class="l"><svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="#2f6f9f" stroke-width="2.4" stroke-linecap="round"><path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/></svg>vlak-followeru.vercel.app</div>'
                          f'<div class="av">{av}</div></div>')
        K = path([(0, -5.2, 5, 17, 6.8, 3.2, 0), (3.0, 6.8, 5, 18, 10.8, 3.2, 0)])
        await pg.evaluate(fx(ease + "window.__cp=PATH(%s,t);" % K + pop("sh", .1, False) + "".join(pop(f"a{i}", .9 + i * .18) for i in range(4))))
        await pg.evaluate(ov('<div class="eb">Tak pošli vlak</div><div class="ttl"><y>kamarádům</y></div>'))
        cues = {T(1.55): ov('<div class="eb">a dojedeme</div><div class="ttl">tam<br><y>spolu</y></div>')}
    elif name == "c8_end":      # Díky, že jste s námi!
        ctx, pg = await page(b)
        await setfull(pg, '<canvas id="fw" width="1080" height="1920"></canvas><div class="big34" id="bg" style="top:1370px;font-size:200px;transform:scale(0)">10 000</div>')
        K = path([(0, 27 + LO, 3.0, 12, 9.5 + LO, 3.6, 0), (2.75, 25 + LO, 3.4, 13.5, 9.5 + LO, 3.6, 0)])
        await pg.evaluate(fx(ease + "window.__cp=PATH(%s,t);" % K + once("h", .15, "Game.toot()") + pop("bg", .35)
                             + fireworks([[.3, 280, 440, 45], [.6, 800, 380, 45], [.95, 540, 300, 45], [1.4, 300, 520, 45], [1.8, 780, 460, 45]])))
        await pg.evaluate(ov('<div class="eb">Díky, že jste</div><div class="ttl"><y>s námi!</y></div>'))
    await film.record(pg, name, L, cues=cues)
    await ctx.close()

async def main():
    names = sys.argv[1:] or ORDER
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
        for n in names: await shot(n, b)
        await b.close()

if __name__ == "__main__":
    asyncio.run(main())

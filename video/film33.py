# Díl 33: Plníme přání. Šest přání z komentářů, každé opravdu postavené ve vagonu na webu.
# Začátky vět: 0, 2.85, 4.64, 6.45, 7.52, 9.08, 10.72, 13.05, 15.48, 16.69, 18.39, 21.73, 23.63, 25.03 | konec ≈ 26.53. Bez emoji.
import asyncio, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film, film2, film3, film4, film5, film23, film24, film30, film32
from playwright.async_api import async_playwright

ROOT = os.path.dirname(os.path.abspath(__file__))
ov, T, steps, fx, ease = film2.ov, film3.T, film3.steps, film4.fx, film4.ease
setfull, pop, fireworks = film5.setfull, film23.pop, film23.fireworks
REAL = json.load(open(os.path.join(ROOT, "data", "roster32.json")))
# tři přející zatím nemají na webu veřejnou jízdenku: ve videu sedí ve volných vagonech (na webu se jim přání zapne, až nastoupí)
EXTRA_R = [[2953, "paveljanosovsky", {"coat": "#2f6f9f", "hat": "ksilt", "pet": "zadny", "item": "nic", "hair": "#4a3020", "skin": "#e0b08a"}],
           [2964, "dominika_8_0_8", {"coat": "#111111", "hat": "zadna", "pet": "kocka", "item": "nic", "hair": "#1c1410", "skin": "#e8c09a"}],
           [3043, "machac.matyas", {"coat": "#c4453a", "hat": "zadna", "pet": "zadny", "item": "nic", "hair": "#6b4a2a", "skin": "#e0b08a"}]]
film30.REAL = sorted(REAL + EXTRA_R, key=lambda e: e[0])
film30.N = film32.N

W = {"raptor": 2953, "manutd": 2042, "blackpink": 2964, "xmas": 2993, "gym": 3043, "bff": 3025}
LEN = {"c1_intro": 4.64, "c2_raptor": 2.9, "c3_manutd": 3.22, "c4_bp": 2.35, "c5_xmas": 2.45, "c6_gym": 2.93, "c7_bff": 3.36, "c8_cta": 6.3}
ORDER = list(LEN)
EXTRA = film32.EXTRA + r"""
#ov .eb.nk{text-transform:none;letter-spacing:.04em}
.cards33{position:absolute;left:44px;right:44px;top:540px;display:grid;grid-template-columns:1fr 1fr;gap:24px}
.cd33{position:relative;background:#fff;border-radius:30px;padding:26px 26px;box-shadow:0 14px 36px rgba(10,20,40,.3);transform:scale(0)}
.cd33 b{display:block;font:800 36px/1.1 IS,sans-serif;color:#13324a;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.cd33 span{display:block;margin-top:10px;font:700 42px/1.12 IS,sans-serif;color:#4a5a66}
.cd33 i{position:absolute;right:-14px;top:-18px;width:76px;height:76px;border-radius:50%;background:#2fae5a;color:#fff;display:grid;place-items:center;box-shadow:0 8px 20px rgba(0,0,0,.3);transform:scale(0)}
.wbox33{position:absolute;left:90px;right:90px;top:600px;background:#fff;border-radius:40px;box-shadow:0 22px 60px rgba(10,20,40,.38);padding:30px 34px;transform:scale(0)}
.wbox33 .h{font:800 34px/1 IS,sans-serif;color:#6a7a86}
.wbox33 .t{margin-top:16px;font:700 56px/1.15 IS,sans-serif;color:#13324a;min-height:66px}
.wbox33 .cur{display:inline-block;width:5px;height:56px;background:#2f6f9f;margin-left:4px;vertical-align:middle}
"""
CHECK = '<svg width="46" height="46" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
WISH = [("@paveljanosovsky", "velociraptor"), ("@pep4_j1lek.17", "Manchester United"), ("@dominika_8_0_8", "plakáty BLACKPINK"),
        ("@simisimi580", "vánoční stromeček"), ("@machac.matyas", "činky"), ("@lejlus_xx", "místo pro kamarádku")]

def path(keys, off="X"):
    return film32.path(keys, off)

async def page(b, n, z=.3):
    ctx, pg = await film30.site_mk(b, n=film32.N, alpine=True)
    await pg.add_style_tag(content=EXTRA)
    await pg.evaluate(f"()=>Game.jump({n},{z})"); await steps(pg, 200)
    await pg.evaluate(film32.CAM)
    await pg.evaluate("()=>{window.IX=()=>__G.interior.position.x}")
    return ctx, pg

def title(nick, ttl):
    return ov(f'<div class="eb nk">{nick}</div><div class="ttl">{ttl}</div>')

async def interior_shot(b, n, K, extra_js=""):
    ctx, pg = await page(b, n)
    await pg.evaluate(fx(ease + "const X=IX();window.__cp=PATH(%s,t);" % K + extra_js))
    return ctx, pg

async def shot(name, b):
    L = LEN[name]; cues = {}
    if name == "c1_intro":      # Šest z vás napsalo, co chce mít ve vagonu. A my jsme to fakt udělali.
        ctx, pg = await page(b, 2990, .95)
        cards = "".join(f'<div class="cd33" id="k{i}"><b>{n}</b><span>{w}</span><i id="ck{i}">{CHECK}</i></div>' for i, (n, w) in enumerate(WISH))
        await setfull(pg, f'<div style="position:absolute;inset:0;background:rgba(12,30,50,.28)"></div><div class="cards33">{cards}</div>')
        K = path([(0, 8, 9, 22, -6, 2.5, 0), (4.64, -12, 9, 22, -26, 2.5, 0)])
        js = "const X=__G.slots.find(s=>s.n===2990).g.position.x;window.__cp=PATH(%s,t);" % K
        js += "".join(pop(f"k{i}", .25 + i * .3) for i in range(6)) + "".join(pop(f"ck{i}", 2.95 + i * .17) for i in range(6))
        await pg.evaluate(fx(ease + js))
        await pg.evaluate(ov('<div class="eb">Napsali jste nám</div><div class="ttl">co chcete<br><y>ve vagonu</y></div>'))
        cues = {T(2.85): ov('<div class="eb">A my jsme to</div><div class="ttl">fakt<br><y>udělali</y></div>')}
    elif name == "c2_raptor":   # Pavel chtěl velociraptora. Tady ho máš.
        K = path([(0, -.1, 2.7, 4.9, -1.45, 2.65, .6), (1.75, -.45, 2.7, 4.4, -1.45, 2.65, .7), (1.95, -.9, 2.95, 3.1, -1.32, 2.95, 1.0), (2.9, -1.0, 2.95, 2.95, -1.32, 2.97, 1.0)])
        ctx, pg = await interior_shot(b, W["raptor"], K, "window.__rt=t<1.81?1:t-1.81;")
        await pg.evaluate(title("@paveljanosovsky", "chtěl<br><y>velociraptora</y>"))
        cues = {T(1.81): title("@paveljanosovsky", "tady<br><y>ho máš</y>")}
    elif name == "c3_manutd":   # Pepa fandí Manchesteru. Takže všechno červený.
        K = path([(0, -1.15, 2.95, .55, -1.55, 2.85, -1.3), (1.5, -1.3, 2.9, .8, -1.55, 2.95, -1.3), (1.75, .2, 2.7, 4.6, 0, 2.6, -.6), (3.22, .5, 2.75, 4.0, 0, 2.7, -.6)])
        ctx, pg = await interior_shot(b, W["manutd"], K)
        await pg.evaluate(title("@pep4_j1lek.17", "fandí<br><y>Manchesteru</y>"))
        cues = {T(1.56): title("@pep4_j1lek.17", "všechno<br><y>červené</y>")}
    elif name == "c4_bp":       # Dominika chtěla plakáty BLACKPINK.
        K = path([(0, -.35, 3.0, 3.9, 0, 2.95, -1.0), (2.35, .3, 3.05, 3.15, 0, 3.0, -1.0)])
        ctx, pg = await interior_shot(b, W["blackpink"], K)
        await pg.evaluate(title("@dominika_8_0_8", "plakáty<br><y>BLACKPINK</y>"))
    elif name == "c5_xmas":     # Simi dostala vánoční stromeček.
        K = path([(0, -1.0, 2.35, 2.5, -1.95, 2.2, .42), (2.45, -2.75, 2.55, 2.35, -1.95, 2.3, .42)])
        ctx, pg = await interior_shot(b, W["xmas"], K)
        await pg.evaluate(title("@simisimi580", "vánoční<br><y>stromeček</y>"))
    elif name == "c6_gym":      # Matyáš má činky, ať může makat i ve vlaku.
        K = path([(0, -.75, 2.45, 3.1, -1.95, 1.95, .4), (1.05, -1.0, 2.45, 2.8, -1.95, 1.95, .4), (1.25, .1, 2.75, 3.9, -.4, 2.1, 0), (2.93, -.1, 2.7, 3.5, -.4, 2.1, 0)])
        ctx, pg = await interior_shot(b, W["gym"], K)
        await pg.evaluate(title("@machac.matyas", "má<br><y>činky</y>"))
        cues = {T(1.21): title("@machac.matyas", "ať může<br><y>makat</y>")}
    elif name == "c7_bff":      # A Lejla má vedle sebe místo pro nejlepší kamarádku.
        K = path([(0, .9, 2.6, 3.9, 1.9, 2.6, .4), (3.36, 1.5, 2.75, 3.6, 1.9, 2.8, .3)])
        ctx, pg = await interior_shot(b, W["bff"], K)
        await pg.evaluate(title("@lejlus_xx", "místo pro<br><y>kamarádku</y>"))
    elif name == "c8_cta":      # Chceš taky něco do svýho vagonu? Napiš to do komentářů. Další přání splníme.
        ctx, pg = await page(b, 3000, .9)
        await setfull(pg, '<canvas id="fw" width="1080" height="1920"></canvas><div class="wbox33" id="wb"><div class="h">Tvoje přání</div><div class="t"><span id="ty"></span><span class="cur" id="cu"></span></div></div>')
        K = path([(0, -6, 4.5, 15, 0, 4.0, 0), (6.3, 6, 4.8, 15.5, 0, 4.2, 0)])
        js = ("const X=SL().g.position.x;window.__cp=PATH(%s,t);const s='Chci do vagonu…';const k=Math.max(0,Math.min(s.length,Math.floor((t-.5)/.07)));"
              "document.getElementById('ty').textContent=s.slice(0,k);document.getElementById('cu').style.opacity=(Math.floor(t*2.5)%%2)?0:1;"
              "{const q=t-3.3;if(q>0)document.getElementById('wb').style.opacity=Math.max(0,1-q/.25)}") % K
        await pg.evaluate(fx(ease + js + pop("wb", .15, False) + fireworks([[3.45, 280, 520, 45], [3.85, 800, 440, 45], [4.3, 540, 330, 45], [5.0, 320, 600, 45]])))
        await pg.evaluate(ov('<div class="eb">Chceš taky něco</div><div class="ttl">do svého<br><y>vagonu?</y></div>'))
        cues = {T(1.9): ov('<div class="eb">Napiš to</div><div class="ttl">do<br><y>komentářů</y></div>'),
                T(3.3): ov('<div class="eb">Další přání</div><div class="ttl"><y>splníme</y></div>')}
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

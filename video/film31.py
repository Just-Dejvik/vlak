# Díl 31: Společenský vagón – hlasování (1 herna, 2 bazén, 3 kino, 4 zimní zahrada), zlatý vagón pro 3 000., chybí 66.
# Začátky vět: 0, 3.16, 7.93, 9.08, 10.26, 11.28, 13.20, 15.00, 19.30, 21.59 | konec ≈ 23.85. Bez emoji.
import asyncio, base64, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film, film2, film3, film4, film5, film23, film30
from playwright.async_api import async_playwright

ROOT = os.path.dirname(os.path.abspath(__file__))
ov, T, steps, fx, ease = film2.ov, film3.T, film3.steps, film4.fx, film4.ease
setfull, pop, fireworks = film5.setfull, film23.pop, film23.fireworks
ROOMS = open(os.path.join(ROOT, "rooms31.js"), encoding="utf-8").read()
NAMES = [("herna", "Herna"), ("bazen", "Bazén"), ("kino", "Kino"), ("zahrada", "Zimní zahrada")]
N = 2934
LEN = {"c1_hook": 3.25, "c2_plan": 4.85, "c3_opts": 5.35, "c4_vote": 1.9, "c5_gold": 4.4, "c6_end": 4.65}
ORDER = list(LEN)
CAM = ("()=>{window.__ck=0;window.__camOv=(cam)=>{const X=window.__G.interior.position.x;const k=window.__ck||0;"
       "cam.position.set(X+k*.9,4.2-k*.7,11.5-k*3.6);cam.lookAt(X+k*.6,2.3-k*.15,-.6)}}")
EXTRA = r"""
.num31{position:absolute;left:0;right:0;text-align:center}
.num31 span{display:inline-flex;align-items:center;gap:30px;background:#13324a;color:#fff;border-radius:999px;padding:18px 54px 18px 18px;font:900 100px/1 BS,sans-serif;text-transform:uppercase;letter-spacing:.02em;box-shadow:0 16px 40px rgba(0,0,0,.35);transform:scale(0)}
.num31 b{display:grid;place-items:center;width:130px;height:130px;border-radius:50%;background:#ffd23f;color:#13324a;font:900 100px/1 BS,sans-serif}
.grid31{position:absolute;left:40px;right:40px;top:600px;display:grid;grid-template-columns:1fr 1fr;gap:26px}
.grid31 div{position:relative;border-radius:30px;overflow:hidden;box-shadow:0 14px 34px rgba(0,0,0,.35);transform:scale(0);background:#000}
.grid31 img{display:block;width:100%;height:290px;object-fit:cover}
.grid31 b{position:absolute;left:16px;top:16px;width:92px;height:92px;border-radius:50%;background:#ffd23f;color:#13324a;display:grid;place-items:center;font:900 72px/1 BS,sans-serif}
.grid31 i{position:absolute;left:0;right:0;bottom:0;padding:12px 18px;background:linear-gradient(transparent,rgba(0,0,0,.75));color:#fff;font:800 44px/1 IS,sans-serif;font-style:normal}
"""

def tile(name):
    from PIL import Image
    im = Image.open(os.path.join(ROOT, "data", f"room31_{name}.jpg")).crop((0, 690, 1080, 1210))
    p = f"/tmp/tile31_{name}.jpg"; im.save(p, quality=86)
    return "data:image/jpeg;base64," + base64.b64encode(open(p, "rb").read()).decode()

async def room_page(b):
    ctx, pg = await film30.site_mk(b)
    await pg.add_style_tag(content=EXTRA)
    await pg.evaluate("()=>Game.jump(1,0)"); await steps(pg, 220)
    await pg.evaluate(ROOMS); await pg.evaluate(CAM)
    return ctx, pg

async def shot(name, b):
    L = LEN[name]; cues = {}
    if name == "c1_hook":       # Postavíme ve vlaku vagón, který vyberete vy!
        ctx, pg = await room_page(b)
        await pg.evaluate("()=>setRoom('herna')")
        sw = [0, .75, 1.5, 2.25]
        js = ("{const sw=[%s],nm=['herna','bazen','kino','zahrada'];let k=0;sw.forEach((s,i)=>{if(t>=s)k=i});if(window.__r!==k){window.__r=k;setRoom(nm[k])}"
              "window.__ck=Math.min(1,(t-sw[k])/.75)*.55;roomTick(t)}") % ",".join(map(str, sw))
        await pg.evaluate(fx(ease + js))
        await pg.evaluate(ov('<div class="eb">Postavíme ve vlaku</div><div class="ttl">vagon, který<br><y>vyberete vy!</y></div>'))
    elif name == "c3_opts":     # Jednička herna, dvojka bazén, trojka kino, čtyřka zimní zahrada.
        ctx, pg = await room_page(b)
        await pg.evaluate("()=>setRoom('herna')")
        sw = [0, 1.15, 2.33, 3.35]
        badges = "".join(f'<div class="num31" style="top:1395px"><span id="n{i}" style="position:absolute;left:50%;margin-left:-50%;opacity:0"><b>{i + 1}</b>{nm}</span></div>' for i, (_, nm) in enumerate(NAMES))
        await setfull(pg, badges)
        js = ("{const sw=[%s],nm=['herna','bazen','kino','zahrada'];let k=0;sw.forEach((s,i)=>{if(t>=s)k=i});if(window.__r!==k){window.__r=k;setRoom(nm[k])}"
              "window.__ck=Math.min(1,(t-sw[k])/1.1);roomTick(t);"
              "for(let i=0;i<4;i++){const e=document.getElementById('n'+i);const q=t-sw[i];const on=i===k;e.style.opacity=on?1:0;e.style.transform=`translateX(-50%%) scale(${on?(q<.2?B(q/.2):1):0})`;e.style.left='50%%';e.style.marginLeft='0'}}") % ",".join(map(str, sw))
        await pg.evaluate(fx(ease + js))
        await pg.evaluate(ov('<div class="eb">Možnost 1</div><div class="ttl"><y>Herna</y></div>'))
        cues = {T(1.15): ov('<div class="eb">Možnost 2</div><div class="ttl"><y>Bazén</y></div>'),
                T(2.33): ov('<div class="eb">Možnost 3</div><div class="ttl"><y>Kino</y></div>'),
                T(3.35): ov('<div class="eb">Možnost 4</div><div class="ttl">Zimní<br><y>zahrada</y></div>')}
    elif name == "c4_vote":     # Napište číslo do komentářů!
        ctx, pg = await film30.site_mk(b)
        await pg.add_style_tag(content=EXTRA)
        await pg.evaluate("()=>Game.jump(1,.7)"); await steps(pg, 200)
        tiles = "".join(f'<div id="t{i}"><img src="{tile(k)}"><b>{i + 1}</b><i>{nm}</i></div>' for i, (k, nm) in enumerate(NAMES))
        await setfull(pg, f'<div style="position:absolute;inset:0;background:rgba(14,26,38,.55)"></div><div class="grid31">{tiles}</div>')
        await pg.evaluate(fx(ease + "".join(pop(f"t{i}", .05 + i * .12) for i in range(4))))
        await pg.evaluate(ov('<div class="eb">Napište číslo</div><div class="ttl">do<br><y>komentářů!</y></div>'))
    elif name == "c2_plan":     # Až nás bude 3 000, přidáme za lokomotivu společenský vagón pro všechny.
        ctx, pg = await film30.site_mk(b)
        await pg.add_style_tag(content=EXTRA)
        await pg.evaluate("()=>Game.jump(0,.75)"); await steps(pg, 220)
        await pg.evaluate("()=>Game.flyTo(1,.5)")
        await setfull(pg, '<div class="kp7" style="top:1000px"><span id="sv" style="background:#ffd23f;color:#13324a">Společenský vagon</span></div>')
        await pg.evaluate(fx(ease + pop("sv", 1.45)))
        await pg.evaluate(ov('<div class="eb">Až nás bude</div><div class="ttl"><y>3 000</y></div>'))
        cues = {T(1.4): ov('<div class="eb">Za lokomotivu přidáme</div><div class="ttl">vagon<br><y>pro všechny</y></div>')}
    elif name == "c5_gold":     # A kdo nastoupí jako 3 000., dostane k tomu svůj zlatý vagón.
        ctx, pg = await film30.site_mk(b, n=3000, gold=True)
        await pg.evaluate("()=>Game.jump(2994,.7)"); await steps(pg, 240)
        await pg.evaluate("()=>Game.flyTo(3000,.42)")
        await setfull(pg, '<canvas id="fw" width="1080" height="1920"></canvas>')
        await pg.evaluate(fx(ease + fireworks([[1.9, 300, 1300, 45], [2.5, 800, 1250, 45], [3.2, 540, 1350, 45]])))
        await pg.evaluate(ov('<div class="eb">Kdo nastoupí jako</div><div class="ttl"><y>3 000.</y></div>'))
        cues = {T(1.84): ov('<div class="eb">dostane k tomu</div><div class="ttl">svůj<br><y>zlatý vagon</y></div>')}
    elif name == "c6_end":      # Chybí nám už jen 66 lidí. Odkaz je v biu!
        ctx, pg = await film30.site_mk(b)
        await pg.evaluate("()=>Game.jump(0,.62)"); await steps(pg, 220)
        await setfull(pg, '<canvas id="fw" width="1080" height="1920"></canvas><div class="kc7" id="pc" style="top:600px;transform:scale(0)"><div class="kb7">Cesta k 3 000</div>'
                          f'<div class="row7" style="margin-top:0;color:#1e2a33;font-size:64px"><span><b style="color:#2f6f9f">{N:,}</b></span><span><b>3 000</b></span></div>'.replace(",", " ")
                          + f'<div class="prog7"><i id="pb"></i></div><div class="row7"><span>už nás je</span><span>chybí <b>{3000 - N}</b></span></div></div>'
                          '<div class="kp7" style="top:1000px"><span id="fb" style="background:#2f6f9f;color:#fff">Sledovat @vlak.followeru</span></div>')
        await pg.evaluate(fx(ease + pop("pc", .1) + "{const u=Math.min(1,Math.max(0,(t-.3)/1.3)),e=1-Math.pow(1-u,3);document.getElementById('pb').style.width=(e*%.1f)+'%%'}" % (N / 30)
                             + pop("fb", 2.3) + fireworks([[2.4, 300, 480, 45], [3.0, 800, 400, 45], [3.6, 540, 330, 45]])))
        await pg.evaluate(ov('<div class="eb">Chybí nám už jen</div><div class="ttl"><y>66 lidí</y></div>'))
        cues = {T(2.29): ov('<div class="eb">Odkaz na web</div><div class="ttl">je v <y>biu</y></div>')}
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

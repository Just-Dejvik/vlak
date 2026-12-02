# Díl 26: Vybrali jste most… most se zřítí, lokomotiva + 3 vagóny visí nad propastí → záchranný event na webu.
import asyncio, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film, film2, film3, film4, film5, film6, film12, film21, film23, film24
from playwright.async_api import async_playwright

ROOT = os.path.dirname(os.path.abspath(__file__))
ov, T, steps, fx, ease = film2.ov, film3.T, film3.steps, film4.fx, film4.ease
setfull = film5.setfull
fireworks, pop = film23.fireworks, film23.pop
REAL = json.load(open(os.path.join(ROOT, "data", "roster25.json")))
N = max(e[0] for e in REAL)
HERO_W = 24   # ukázkový vagón hrdiny (volné číslo, „tvůj vagón“)
REAL = [e for e in REAL if e[0] != HERO_W] + [[HERO_W, "tvuj_nick", {"coat": "#2f6f9f", "hat": "cepice", "pet": "pes", "item": "hrnek", "hair": "#6b4a2c", "skin": "#f1c9a5"}]]
EV = {"id": "r1", "kind": "rescue", "start": 0, "end": 9e15, "goal": 80000, "bonus": 0, "hang": 3, "peakAt": N, "done": False}
STATE = film24.ST % (N, N, json.dumps(film24.ROUTE2), "barcelona", json.dumps(film12.SUP))
EXTRA = r"""
#fw{position:absolute;left:0;top:0;width:1080px;height:1920px}
.plate{display:none!important}
.big{position:absolute;left:0;right:0;text-align:center;font:900 190px/.95 BS,sans-serif;color:#ffd23f;-webkit-text-stroke:14px #13324a;paint-order:stroke fill;transform:scale(0)}
.stop{position:absolute;left:0;right:0;top:1230px;text-align:center;transform:scale(0)}
.stop span{display:inline-block;background:#c0302a;color:#fff;border:10px solid #fff;border-radius:34px;padding:26px 52px;font:900 110px/1 BS,sans-serif;box-shadow:0 18px 40px rgba(0,0,0,.4);text-transform:uppercase}
.rw{position:absolute;left:0;right:0;top:1300px;display:grid;gap:24px;justify-items:center}
.rw div{background:#fff;border-radius:30px;padding:22px 40px;font:800 60px/1 IS,sans-serif;color:#1e2a33;box-shadow:0 12px 30px rgba(0,0,0,.3);transform:scale(0)}
#rescue .r-top{display:none!important}
#rescue{zoom:2.5}
.coal-pill{zoom:2.3;top:auto!important;bottom:190px}
"""
# začátky vět: 0, 1.40, 2.35, 4.53, 6.18, 9.90, 13.45, 17.15, 19.88, 25.34, 26.78, 27.54, 29.13 | konec 31.67
BR = {"g1_rush": ("a_rush", 2.45), "g2_onbridge": ("l_onbridge", 2.28), "g3_collapse": ("m_collapse", 1.75), "g4_hang": ("n_hang", 3.82)}
SITE = {"g5_web": 3.65, "g6_rope": 3.8, "g7_rise": 2.83, "g8_hero": 5.56, "g9_end": 6.43}

async def bridge_shot(name, b):
    ctx, pg = await film21.mk(b)
    sc, L = BR[name]
    await pg.evaluate("([n,d])=>SHOT(n,{d})", [sc, L])
    cues = {}
    if name == "g1_rush":
        await pg.evaluate(ov('<div class="eb">Vybrali jste…</div><div class="ttl huge"><y>Most!</y> 💀</div>'))
        cues = {T(1.38): ov('<div class="eb">Tak jedeme!</div><div class="ttl huge"><y>Plnou parou</y> 🚂</div>')}
    elif name == "g2_onbridge":
        await pg.evaluate(ov('<div class="eb">Starý most</div><div class="ttl">Vrže…<br><y>praská…</y> 😬</div>'))
    elif name == "g3_collapse":
        await pg.evaluate(ov('<div class="eb">A ten…</div><div class="ttl huge"><y>Nevydržel!</y> 💥</div>'))
    elif name == "g4_hang":
        await pg.evaluate(ov('<div class="eb">Lokomotiva + 3 vagóny</div><div class="ttl">Visí nad<br><y>propastí!</y> 😱</div>'))
    await film.record(pg, name, L, cues=cues)
    await ctx.close()

async def site_mk(b, shown):
    ctx, pg = await film6.mk(b)
    await pg.add_style_tag(content=film12.EXTRA + EXTRA)
    await pg.route("**/api/coal*", lambda r: r.fulfill(body=json.dumps(
        {"ev": EV, "active": True, "total": shown, "players": 1248, "top": [["adinka_kadinkaa", 950], ["denis_.v15", 870], ["x.flaj.x", 640], [None, 600], ["kubisek", 420]], "mine": 0, "now": 0}
        if r.request.method == "GET" else {"added": 1, "total": shown, "mine": 40, "done": False, "goal": 80000}), content_type="application/json"))
    await pg.evaluate("()=>{const f=document.getElementById('full');f.style.display='none';f.innerHTML=''}")
    await pg.evaluate(film2.TRAIN % (N, json.dumps(REAL), "null"))
    await pg.evaluate(STATE)
    await pg.evaluate("ev=>{S.coal=ev;S.heroes=['tvuj_nick'];RS.total=RS.shown=%d;Game.refreshWagon();document.querySelectorAll('.plate').forEach(e=>e.style.setProperty('display','none','important'))}" % shown, EV)
    await pg.evaluate(film3.NODRV)
    return ctx, pg

async def site_shot(name, b):
    L = SITE[name]; cues = {}
    shown = {"g5_web": 900, "g6_rope": 12000, "g7_rise": 6000, "g8_hero": 30000, "g9_end": 2500}[name]
    ctx, pg = await site_mk(b, shown)
    if name in ("g5_web", "g7_rise", "g9_end"):
        await pg.evaluate("()=>Game.rescueView(true)"); await steps(pg, 260)
    if name == "g5_web":     # Vlak teď nepojede dál, dokud ho společně nevytáhnete.
        await setfull(pg, '<div class="stop" id="st"><span>⛔ Vlak stojí</span></div>')
        await pg.evaluate(fx(ease + pop("st", .35)))
        await pg.evaluate(ov('<div class="eb">Vlak teď</div><div class="ttl">nepojede<br><y>dál!</y></div>'))
        cues = {T(1.7): ov('<div class="eb">Dokud ho společně</div><div class="ttl huge"><y>nevytáhnete!</y></div>')}
    elif name == "g6_rope":  # Jdi na web, otevři záchranu a táhni prstem za lano.
        await pg.evaluate("()=>{myTicket={nick:'tvuj_nick',token:'x',wagon:%d};Game.rescueView(true);openRescue()}" % HERO_W); await steps(pg, 120)
        # simulované tahání prstem: každých 0,42 s jeden švih dolů
        js = ("{const cv=document.getElementById('rRope');if(!cv)return;const r=cv.getBoundingClientRect();const cyc=.42,ph=(t%cyc)/cyc,i=Math.floor(t/cyc);const x=r.left+r.width/2,y0=r.top+r.height*.2;"
              "const st=window.__pp||(window.__pp={i:-1,down:false});if(t<.5)return;if(st.i!==i){if(st.down)cv.dispatchEvent(new PointerEvent('pointerup',{pointerId:7,clientX:x,clientY:y0+150,bubbles:true}));"
              "cv.dispatchEvent(new PointerEvent('pointerdown',{pointerId:7,clientX:x,clientY:y0,bubbles:true}));st.i=i;st.down=true;st.y=y0}"
              "if(st.down&&ph<.75){const ny=y0+ph/.75*160;cv.dispatchEvent(new PointerEvent('pointermove',{pointerId:7,clientX:x,clientY:ny,bubbles:true}));}"
              "RS.shown=Math.max(RS.shown,12000+t*2600)}")
        await pg.evaluate(fx(js))
        cues = {}
    elif name == "g7_rise":  # Každý tah zvedne vlak o kousek výš.
        await setfull(pg, '<div class="rw"><div id="r1">🪢 1 tah = <b style="color:#2f6f9f">vlak výš</b> ⬆️</div></div>')
        await pg.evaluate(fx(ease + pop("r1", .3) + "{RS.shown=6000+Math.min(1,t/1.9)*66000}"))
        await pg.evaluate(ov('<div class="eb">Každý tah</div><div class="ttl">zvedne vlak<br><y>výš!</y> ⬆️</div>'))
    elif name == "g8_hero":  # Pět nejlepších tahačů dostane medaili a modré majáky.
        await pg.evaluate("()=>{Game.jump(%d,.5)}" % HERO_W); await steps(pg, 200)
        await pg.add_style_tag(content=".lbl{display:none!important}")
        await setfull(pg, '<canvas id="fw" width="1080" height="1920"></canvas><div class="rw"><div id="r1">🎖️ Medaile <b style="color:#b8860b">Hrdina záchrany</b></div><div id="r2">🚨 Modré majáky na vagón</div></div>')
        await pg.evaluate(fx(ease + pop("r1", 1.5) + pop("r2", 3.2) + fireworks([[1.4, 300, 520, 45], [1.8, 800, 470, 0], [3.3, 540, 380, 50]])))
        await pg.evaluate(ov('<div class="eb">Top 5 tahačů</div><div class="ttl">dostane<br><y>odměnu!</y> 🏆</div>'))
        cues = {T(.3): "()=>{Game.flyTo(%d,.56)}" % HERO_W, T(3.0): ov('<div class="eb">Top 5 tahačů</div><div class="ttl">Záchranářský<br><y>vagón!</y> 🚨</div>')}
    elif name == "g9_end":   # Nemáš ještě jízdenku? Nastup, odkaz na web je v biu. Tak tahejte!
        await pg.evaluate(ov('<div class="eb">Nemáš ještě</div><div class="ttl"><y>jízdenku?</y> 🎫</div>'))
        await setfull(pg, '<div style="position:absolute;left:0;right:0;top:1330px;text-align:center"><span id="fb" style="display:inline-block;background:#2f6f9f;color:#fff;border-radius:22px;padding:24px 56px;font:800 66px/1 IS,sans-serif;box-shadow:0 12px 30px rgba(0,0,0,.25);transform:scale(0)">🎫 Nastoupit do vlaku</span></div>'
                      '<div class="big" id="tt" style="top:760px;font-size:200px">Tak<br>tahejte! 🪢</div>')
        await pg.evaluate(fx(ease + pop("fb", 1.45) + pop("tt", 3.8) + "{if(t>3.6)document.getElementById('fb').style.opacity=Math.max(0,1-(t-3.6)/.2)}"))
        cues = {T(1.42): ov('<div class="eb">Nastup!</div><div class="ttl">Odkaz na web<br><y>je v biu</y> 👆</div>'), T(3.75): ov('<div class="eb">@vlak.followeru</div><div class="ttl"><y>Vytáhni vlak!</y></div>')}
    await film.record(pg, name, L, cues=cues)
    await ctx.close()

async def main():
    names = sys.argv[1:] or list(BR) + list(SITE)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
        for n in names:
            await (bridge_shot(n, b) if n in BR else site_shot(n, b))
        await b.close()

if __name__ == "__main__":
    asyncio.run(main())

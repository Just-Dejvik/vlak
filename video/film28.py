# Díl 28: Projeli jsme Lyon, přes hory k moři, +193 → 2 695, do Marseille 166 km, do Barcelony 588 km,
# jubilejní 3 000. cestující dostane zlatý vagon, chybí 305 lidí. Bez emoji.
import asyncio, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film, film2, film3, film4, film5, film6, film7, film12, film23, film24, film27
from playwright.async_api import async_playwright

ROOT = os.path.dirname(os.path.abspath(__file__))
ov, T, steps, fx, ease = film2.ov, film3.T, film3.steps, film4.fx, film4.ease
setfull, fireworks, pop = film5.setfull, film23.fireworks, film23.pop
LIVE = json.load(open(os.path.join(ROOT, "data", "state28.json")))
REAL = json.load(open(os.path.join(ROOT, "data", "roster28.json")))
N = 2695; N0 = 2502; GOLDN = 3000; GOLDNICK = "jubilejni.vagon"
SUP = LIVE["supporters"]
SUPN = [s if isinstance(s, str) else s.get("nick", "") for s in SUP]
STATE = film24.ST % (N, N, json.dumps(film24.ROUTE2), "barcelona", json.dumps(SUP))
EXTRA = film27.EXTRA + r"""
.gold7{position:absolute;left:0;right:0;text-align:center}
.gold7 span{display:inline-block;transform:scale(0);font:900 150px/1 BS,sans-serif;letter-spacing:.02em;
  background:linear-gradient(180deg,#fff3b0 0%,#ffd23f 45%,#c98a12 100%);-webkit-background-clip:text;background-clip:text;color:transparent;
  -webkit-text-stroke:0;filter:drop-shadow(0 6px 0 #6b4306) drop-shadow(0 18px 30px rgba(0,0,0,.45))}
.gold7 small{display:block;font:800 46px/1 IS,sans-serif;color:#fff;letter-spacing:.14em;text-transform:uppercase;margin-top:10px;text-shadow:0 3px 12px rgba(0,0,0,.6)}
.prog7{height:46px;border-radius:999px;background:#e3e9ee;overflow:hidden;margin-top:26px;box-shadow:inset 0 2px 6px rgba(0,0,0,.12)}
.prog7 i{display:block;height:100%;width:0;border-radius:999px;background:linear-gradient(90deg,#2f6f9f,#4fa3d9 70%,#ffd23f)}
.row7{display:flex;justify-content:space-between;font:800 44px/1 IS,sans-serif;color:#5b6b78;margin-top:16px}
.row7 b{color:#c98a12}
"""
# začátky vět: 0, 1.50, 4.38, 8.36, 11.68, 14.51, 17.26, 18.26, 20.85, 23.03, 25.03, 27.20, 28.67 | konec ≈ 31.67
LEN = {"m1_lyon": 4.5, "m2_new": 7.4, "m3_map": 5.7, "m4_gold": 7.9, "m5_end": 6.8}

async def site_mk(b, n=N, gold=False):
    ctx, pg = await film6.mk(b)
    await pg.add_style_tag(content=film12.EXTRA + EXTRA)
    ev = dict(LIVE["coal"])
    await pg.route("**/api/coal*", lambda r: r.fulfill(body=json.dumps({"ev": ev, "active": False, "total": 80012, "players": 57, "top": [], "mine": 0, "now": 0}), content_type="application/json"))
    await pg.evaluate("()=>{const f=document.getElementById('full');f.style.display='none';f.innerHTML=''}")
    roster = REAL + ([[GOLDN, GOLDNICK, {"coat": "#c98a12", "hat": "koruna", "pet": "pes", "item": "nic", "hair": "#6b3f22", "skin": "#f1c9a5"}]] if gold else [])
    await pg.evaluate(film2.TRAIN % (n, json.dumps(roster), "null"))
    await pg.evaluate(STATE)
    await pg.evaluate("([ev,h,g])=>{S.coal=ev;S.heroes=h;if(g)S.supporters=[...S.supporters,g];Game.refreshWagon();Game.setStop(false);Game.setMountains(true)}",
                      [ev, LIVE["heroes"], GOLDNICK if gold else None])
    await pg.evaluate(film3.NODRV)
    return ctx, pg

def mapjs(ids, f):
    # trasa Lyon → Marseille → Barcelona, vlak je na podílu f úseku Lyon–Marseille
    return film27.mapjs(ids).replace("const f=.9735,", "const f=%f," % f).replace("const nm=['Paříž','Lyon','Marseille','Barcelona'];", "const nm=['Lyon','Marseille','Barcelona'];").replace("i==3?", "i==2?")

async def shot(name, b):
    L = LEN[name]; cues = {}
    if name == "m3_map":   # Do Marseille zbývá 166 km a do Barcelony 588.
        ctx, pg = await film6.mk(b)
        await pg.add_style_tag(content=film12.EXTRA + EXTRA)
        MAP = (film7.MAP7.replace('__N__', str(N)).replace('__P__', str(N)).replace('__R__', json.dumps(film24.ROUTE2))
               .replace("S.vote={at:'berlin',deadline:'',options:[]}", "S.vote={at:'barcelona',deadline:'',options:[]};S.bonusKm=100"))
        await pg.evaluate(MAP)
        await pg.evaluate("()=>{const [x,y,w]=__fit(['lyon','marseille','barcelona'],1.3);__vb(x,y,w);window.__V0=[x,y,w]}")
        await pg.evaluate(mapjs(["lyon", "marseille", "barcelona"], 180 / 346))
        js = ("{const r=document.getElementById('trr');const k=(t%1.1)/1.1;r.setAttribute('r',__V0[2]/34*(1+k*1.5));r.style.opacity=1-k}"
              "{const d=[...document.querySelectorAll('#map polyline')][1];d.style.strokeDashoffset=__DL*(1-Math.min(1,t/1.0))}"
              "{const [x,y,w]=__V0;const u=Math.min(1,t/5.5),e=u*u*(3-2*u);__vb(x+w*.04*e,y+w*.05*e,w*(1-.08*e))}")
        await pg.evaluate(fx(ease + js))
        await pg.evaluate(ov('<div class="eb">Do Marseille</div><div class="ttl">zbývá<br><y>166 km</y></div>'))
        cues = {T(2.83): ov('<div class="eb">A do Barcelony</div><div class="ttl"><y>588 km</y></div>')}
        await film.record(pg, name, L, cues=cues); await ctx.close(); return

    if name == "m1_lyon":     # Projeli jsme Lyon! Vlak teď stoupá přes hory a míří k moři.
        ctx, pg = await site_mk(b)
        await pg.evaluate("()=>Game.jump(0,.5)"); await steps(pg, 240)
        await pg.evaluate("()=>Game.flyTo(4,.34)")
        await pg.evaluate(ov('<div class="eb">Další zastávka za námi</div><div class="ttl">Projeli jsme<br><y>Lyon!</y></div>'))
        cues = {T(1.5): ov('<div class="eb">Stoupáme přes hory</div><div class="ttl">a míříme<br><y>k moři</y></div>')}
    elif name == "m2_new":    # +193 → 2 695
        ctx, pg = await site_mk(b, n=N - 5)
        await pg.evaluate("()=>Game.jump(%d,.55)" % (N - 5)); await steps(pg, 220)
        await setfull(pg, '<div class="kc7" style="top:600px"><div class="kn7" id="cw"><span id="cn">+0</span><small id="cs">nových cestujících</small></div></div>')
        adds = [0.9, 1.6, 2.3, 3.0, 3.7]
        js = ("{const ph=t<3.98;const u=ph?Math.min(1,Math.max(0,(t-.2)/2.6)):Math.min(1,(t-3.98)/1.6),e=1-Math.pow(1-u,3);"
              "const v=ph?'+'+Math.round(193*e):Math.round(%d+193*e).toLocaleString('cs-CZ');document.getElementById('cn').textContent=v;"
              "document.getElementById('cs').textContent=ph?'nových cestujících':'cestujících ve vlaku';"
              "const q=t-3.98;document.getElementById('cw').parentNode.style.transform=q>0&&q<.35?`scale(${1+.08*Math.sin(q/.35*Math.PI)})`:''}") % N0
        js += "{const n=%d+[%s].filter(a=>t>=a).length;if(window.__n28!==n){window.__n28=n;Game.setN(n);Game.flyTo(n,.55)}}" % (N - 5, ",".join(map(str, adds)))
        await pg.evaluate(fx(ease + js))
        await pg.evaluate(ov('<div class="eb">Od minulého videa</div><div class="ttl">nastoupilo<br><y>dalších 193</y></div>'))
        cues = {T(3.98): ov('<div class="eb">Ve vlaku je nás už</div><div class="ttl"><y>2 695</y></div>')}
    elif name == "m4_gold":   # A teď pozor! … jubilejní zlatý vagon
        ctx, pg = await site_mk(b, n=GOLDN, gold=True)
        await pg.evaluate("()=>Game.jump(%d,.7)" % (GOLDN - 6)); await steps(pg, 240)
        await setfull(pg, '<canvas id="fw" width="1080" height="1920"></canvas><div class="big" id="pz" style="top:640px;font-size:210px">Pozor!</div>'
                          '<div class="gold7" style="top:930px"><span id="gb">3 000<small>jubilejní cestující</small></span></div>')
        js = ("{const e=document.getElementById('pz');const q=t;e.style.transform=`scale(${q<.25?B(q/.25):q<.85?1:Math.max(0,1-(q-.85)/.15)})`}"
              + pop("gb", 1.3) + "{const e=document.getElementById('gb');const k=t-3.0;e.style.opacity=k<0?1:Math.max(0,1-k/.35);if(k>0)e.style.transform=`scale(${1+k*.6})`}"
              + fireworks([[3.75, 300, 560, 45], [4.2, 790, 470, 45], [4.7, 540, 380, 45], [6.0, 260, 450, 45], [6.4, 820, 520, 45]]))
        await pg.evaluate(fx(ease + js))
        cues = {T(.9): "()=>Game.flyTo(%d,.42)" % GOLDN,
                T(1.0): ov('<div class="eb">Kdo nastoupí jako</div><div class="ttl"><y>3 000.</y> cestující</div>'),
                T(3.59): ov('<div class="eb">dostane jubilejní</div><div class="ttl"><y>Zlatý vagon</y></div>'),
                T(5.2): "()=>Game.flyTo(%d,.2)" % GOLDN,
                T(5.77): ov('<div class="eb">Navržený</div><div class="ttl">přesně<br><y>podle tebe</y></div>')}
    elif name == "m5_end":    # Chybí nám už jen 305 lidí. Dej follow a nastup, odkaz na web je v biu!
        ctx, pg = await site_mk(b)
        await pg.evaluate("()=>Game.jump(0,.62)"); await steps(pg, 220)
        await setfull(pg, '<canvas id="fw" width="1080" height="1920"></canvas>'
                          '<div class="kc7" id="pc" style="top:600px"><div class="kb7">Cesta k zlatému vagonu</div>'
                          '<div class="row7" style="margin-top:0;color:#1e2a33;font-size:64px"><span><b style="color:#2f6f9f">2 695</b></span><span><b>3 000</b></span></div>'
                          '<div class="prog7"><i id="pb"></i></div><div class="row7"><span>už nás je</span><span>chybí <b>305</b></span></div></div>'
                          '<div class="kp7" style="top:1000px"><span id="fb" style="background:#2f6f9f;color:#fff">Sledovat @vlak.followeru</span></div>')
        js = ("{const u=Math.min(1,Math.max(0,(t-.3)/1.4)),e=1-Math.pow(1-u,3);document.getElementById('pb').style.width=(e*89.8)+'%%'}"
              "{const c=document.getElementById('pc');const k=t-2.05;c.style.opacity=k<0?1:Math.max(0,1-k/.3);c.style.transform=`translateY(${k<0?0:-k*140}px)`}")
        js = js.replace("%%", "%")
        await pg.evaluate(fx(ease + js + pop("fb", 2.3) + fireworks([[2.4, 300, 480, 45], [3.1, 800, 400, 45], [3.8, 540, 330, 45], [5.0, 280, 420, 45]])))
        await pg.evaluate(ov('<div class="eb">Chybí nám už jen</div><div class="ttl"><y>305 lidí</y></div>'))
        cues = {T(2.17): ov('<div class="eb">@vlak.followeru</div><div class="ttl">Dej follow<br><y>a nastup!</y></div>'),
                T(3.64): ov('<div class="eb">Odkaz na web</div><div class="ttl">je v <y>biu</y></div>')}
    await film.record(pg, name, L, cues=cues)
    await ctx.close()

async def main():
    names = sys.argv[1:] or list(LEN)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
        for n in names: await shot(n, b)
        await b.close()

if __name__ == "__main__":
    asyncio.run(main())

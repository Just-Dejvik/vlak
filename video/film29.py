# Díl 29: Lavina! Prask, lavina se utrhne, lokomotiva projede, konec vlaku zůstane pod sněhem.
# Na webu je lopata, každé kliknutí odhází kus sněhu, cíl milion lopat, top 5 = Horský záchranář.
# Bez emoji. Začátky vět: 0, 2.29, 3.16, 5.04, 6.99, 9.26, 12.62, 14.35, 15.57, 17.92, 20.89, 24.68, 26.00 | konec ≈ 29.66
import asyncio, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film, film2, film3, film4, film5, film6, film12, film13, film23, film24, film27
from playwright.async_api import async_playwright

ROOT = os.path.dirname(os.path.abspath(__file__))
ov, T, steps, fx, ease = film2.ov, film3.T, film3.steps, film4.fx, film4.ease
setfull, pop = film5.setfull, film23.pop
PAGE = open(os.path.join(ROOT, "avalanche.html"), encoding="utf-8").read()
REAL = json.load(open(os.path.join(ROOT, "data", "roster28.json")))
LIVE = json.load(open(os.path.join(ROOT, "data", "state28.json")))
N = 2720
STATE = film24.ST % (N, N, json.dumps(film24.ROUTE2), "barcelona", json.dumps(LIVE["supporters"]))
GOAL = 1_000_000
HW = next(w for w, n, _ in REAL if 3 <= w <= 30 and n)   # vagón s odznakem do záběru

SCENE = {"a1_ride": 2.4, "a2_crack": .95, "a3_release": 1.95, "a4_escape": 2.0, "a5_bury": 2.35, "a6_aerial": 3.45, "a11_end": 5.1}
SITE = {"a7_web": 3.0, "a8_dig": 2.4, "a9_goal": 3.05, "a10_hero": 3.85}
LEN = {**SCENE, **SITE}
ORDER = ["a1_ride", "a2_crack", "a3_release", "a4_escape", "a5_bury", "a6_aerial", "a7_web", "a8_dig", "a9_goal", "a10_hero", "a11_end"]

EXTRA = film27.EXTRA + r"""
#aval{zoom:2.5}
.coal-pill{zoom:2.3}
.lbl{display:none!important}
.big2{position:absolute;left:0;right:0;text-align:center;font:900 230px/.9 BS,sans-serif;color:#fff;-webkit-text-stroke:16px #13324a;paint-order:stroke fill;transform:scale(0);text-transform:uppercase;letter-spacing:.02em}
.frost{position:absolute;inset:0;pointer-events:none;opacity:0;background:
  radial-gradient(ellipse 75% 60% at 50% 50%,rgba(255,255,255,0) 55%,rgba(225,240,252,.55) 78%,rgba(240,248,255,.95) 100%)}
.fol{position:absolute;left:0;right:0;text-align:center}
.fol span{display:inline-flex;align-items:center;gap:18px;background:#2f6f9f;color:#fff;border-radius:999px;padding:26px 50px;font:800 60px/1 IS,sans-serif;box-shadow:0 16px 40px rgba(0,0,0,.3);transform:scale(0)}
.goal7{position:absolute;left:80px;right:80px;background:rgba(14,26,38,.92);border-radius:40px;padding:36px 44px;color:#fff;box-shadow:0 24px 60px rgba(0,0,0,.35)}
.goal7 .n{font:900 170px/.9 BS,sans-serif;color:#a8e2ff;text-align:center;letter-spacing:-.01em}
.goal7 .l{font:800 54px/1 IS,sans-serif;text-align:center;margin-top:14px;color:#dfe9f2}
.goal7 .bar{height:34px;border-radius:999px;background:rgba(255,255,255,.12);margin-top:30px;overflow:hidden}.goal7 .bar i{display:block;height:100%;width:0;border-radius:999px;background:linear-gradient(90deg,#5fb7ee,#e6f6ff)}
.stop7{position:absolute;left:0;right:0;text-align:center}.stop7 span{display:inline-block;background:#c8261f;color:#fff;border:10px solid #fff;border-radius:30px;padding:20px 46px;font:900 96px/1 BS,sans-serif;letter-spacing:.04em;box-shadow:0 18px 40px rgba(0,0,0,.35);transform:scale(0)}
.badge7{position:absolute;left:0;right:0;text-align:center}
.badge7 .card{display:inline-block;background:rgba(255,255,255,.96);border-radius:40px;padding:34px 46px;box-shadow:0 24px 60px rgba(0,0,0,.3);transform:scale(0)}
.badge7 .row{display:flex;align-items:center;gap:34px}
.badge7 h4{margin:0;font:900 76px/1 BS,sans-serif;color:#b8231d;text-transform:uppercase;letter-spacing:.02em}
.badge7 p{margin:10px 0 0;font:700 44px/1.25 IS,sans-serif;color:#33414d;text-align:left}
"""

SHIELD = ('<svg viewBox="0 0 256 300" width="170" height="200"><path d="M28 18h200v152c0 80-100 130-100 130S28 250 28 170z" fill="#b8231d" stroke="#fff" stroke-width="10"/>'
          '<g stroke="#fff" stroke-width="11" stroke-linecap="round"><path d="M128 70v140M67 105l122 70M67 175l122-70"/></g>'
          '<g stroke="#fff" stroke-width="8" stroke-linecap="round" fill="none"><path d="M113 82l15 12 15-12M113 198l15-12 15 12M72 121l20-2 6-19M184 159l-20 2-6 19M72 159l20 2 6 19M184 121l-20-2-6-19"/></g></svg>')

# ---------------------------------------------------------------- scéna s lavinou
async def scene_mk(b):
    ctx = await b.new_context(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
    pg = await ctx.new_page()
    pg.on("pageerror", lambda e: print("PAGEERR", e, file=sys.stderr))
    await pg.add_init_script(film.INIT)
    await pg.route("**/three.min.js", lambda r: r.fulfill(body=film.THREE, content_type="application/javascript"))
    await pg.route("**/__f/*", lambda r: r.fulfill(body=film.FONTS[r.request.url.rsplit("/", 1)[1]], content_type="font/ttf"))
    await pg.route("http://aval.local/", lambda r: r.fulfill(body=PAGE, content_type="text/html"))
    await pg.goto("http://aval.local/", wait_until="domcontentloaded")
    for _ in range(80):
        if await pg.evaluate("!!window.__ready"): break
        await pg.evaluate("__step(33.33)"); await pg.wait_for_timeout(100)
    await pg.add_style_tag(content=film.CSS + film13.EXTRA + EXTRA)
    await pg.evaluate("()=>{const o=document.createElement('div');o.id='ov';document.body.appendChild(o);const f=document.createElement('div');f.id='full';f.style.cssText='position:fixed;inset:0;z-index:70;display:block';document.body.appendChild(f)}")
    return ctx, pg

async def full(pg, h):
    await pg.evaluate("h=>{const f=document.getElementById('full');f.style.display='block';f.innerHTML=h}", h)

# ---------------------------------------------------------------- web s lavinou
def coal_resp(total):
    return {"ev": {"id": "a1", "kind": "avalanche", "start": 0, "end": 9e15, "goal": GOAL, "bonus": 0, "done": False, "from": 6, "peakAt": N},
            "active": True, "total": total, "players": 1873, "top": [], "mine": 0, "now": 0}

async def site_mk(b, total, ticket=True):
    ctx, pg = await film6.mk(b)
    await pg.add_style_tag(content=film12.EXTRA + EXTRA)
    st = {"total": total, "mine": 0}
    async def coal(r):
        if r.request.method == "POST":
            n = json.loads(r.request.post_data or "{}").get("n", 1); st["total"] += n; st["mine"] += n
            return await r.fulfill(body=json.dumps({"added": n, "total": st["total"], "mine": st["mine"], "done": False, "goal": GOAL}), content_type="application/json")
        await r.fulfill(body=json.dumps(coal_resp(st["total"])), content_type="application/json")
    await pg.route("**/api/coal*", coal)
    await pg.evaluate("()=>{const f=document.getElementById('full');f.style.display='none';f.innerHTML=''}")
    await pg.evaluate(film2.TRAIN % (N, json.dumps(REAL), "null"))
    await pg.evaluate(STATE)
    ev = coal_resp(total)["ev"]
    await pg.evaluate("([ev,t,tk])=>{ev.start=Date.now()-60000;ev.end=Date.now()+864e5*300;S.coal=ev;S.heroes=[];AVS.total=AVS.shown=t;AVS.players=1873;"
                      "if(tk){myTicket={nick:'tvuj.nick',wagon:%d,token:'film',status:'pending',public:true}}Game.refreshWagon();Game.setStop(false);Game.setMountains(true)}" % (N - 40),
                      [ev, total, ticket])
    await pg.evaluate(film3.NODRV)
    return ctx, pg

async def shot(name, b):
    L = LEN[name]; cues = {}
    if name in SCENE:
        ctx, pg = await scene_mk(b)
        await pg.evaluate("([n,d])=>SHOT(n,{d})", [name, L])
        if name == "a1_ride":       # Jedeme přes hory a najednou…
            await pg.evaluate(ov('<div class="eb">Objížďka do Barcelony</div><div class="ttl">Jedeme<br><y>přes hory</y></div>'))
            cues = {T(1.5): ov('<div class="eb">a najednou…</div><div class="ttl"></div>')}
        elif name == "a2_crack":    # …prask!
            await pg.evaluate(ov(''))
            await full(pg, '<div class="big2" id="pk" style="top:760px">Prask!</div>')
            await pg.evaluate(fx(ease + "{const e=document.getElementById('pk');const q=t-.06;e.style.transform=`scale(${q<0?0:q<.22?B(q/.22)*1.08:1+.03*Math.sin(q*30)*Math.exp(-q*4)}) rotate(${-4+Math.sin(t*40)*Math.exp(-t*5)*3}deg)`}"))
        elif name == "a3_release":  # Ze svahu se utrhla lavina!
            await pg.evaluate(ov('<div class="eb">Ze svahu se utrhla</div><div class="ttl huge"><y>Lavina!</y></div>'))
        elif name == "a4_escape":   # Lokomotiva to stihla projet,
            await pg.evaluate(ov('<div class="eb">Lokomotiva</div><div class="ttl">to stihla<br><y>projet!</y></div>'))
        elif name == "a5_bury":     # ale konec vlaku zůstal pod metry sněhu.
            await pg.evaluate(ov('<div class="eb">Ale konec vlaku</div><div class="ttl">je pod<br><y>metry sněhu</y></div>'))
        elif name == "a6_aerial":   # Zasypané jsou stovky vagónů a v nich i ty vaše.
            await pg.evaluate(ov('<div class="eb">Zasypané jsou</div><div class="ttl">stovky<br><y>vagonů</y></div>'))
            cues = {T(1.77): ov('<div class="eb">a v nich</div><div class="ttl">i ty<br><y>vaše</y></div>')}
        elif name == "a11_end":     # Odkaz na web je v biu, tak rychle, než to úplně zamrzne!
            await pg.evaluate(ov('<div class="eb">Odkaz na web</div><div class="ttl">je v <y>biu</y></div>'))
            await full(pg, '<div class="frost" id="fr"></div><div class="fol" style="top:1000px"><span id="fb">Sledovat @vlak.followeru</span></div>')
            await pg.evaluate(fx(ease + pop("fb", .35) + "{const e=document.getElementById('fr');const u=Math.max(0,Math.min(1,(t-1.32)/3.2));e.style.opacity=u*u*(3-2*u)}"))
            cues = {T(1.32): ov('<div class="eb">Rychle, než to</div><div class="ttl">úplně<br><y>zamrzne!</y></div>')}
        await film.record(pg, name, L, cues=cues)
        await ctx.close(); return

    if name == "a7_web":            # Teď potřebujeme vás! Na webu je lopata.
        ctx, pg = await site_mk(b, 31840)
        await pg.evaluate("()=>{Game.avalView(true)}"); await steps(pg, 260)
        await pg.evaluate(ov('<div class="eb">Teď potřebujeme</div><div class="ttl huge"><y>vás!</y></div>'))
        cues = {T(1.73): "()=>{openAval()}", T(1.78): ov('<div class="eb">Na webu je</div><div class="ttl"><y>lopata</y></div>')}
    elif name == "a8_dig":          # Každé kliknutí odhází kus sněhu.
        ctx, pg = await site_mk(b, 31840 + 60)
        await pg.evaluate("()=>{openAval()}"); await steps(pg, 220)
        await pg.evaluate(ov('<div class="eb">Každé kliknutí</div><div class="ttl">odhází<br><y>kus sněhu</y></div>'))
        taps = [round(.25 + i * .19, 2) for i in range(11)]
        js = ("{const c=document.getElementById('aDig');const r=c.getBoundingClientRect();const tp=[%s];for(const a of tp){if(t>=a&&!(window.__tp||{})[a]){window.__tp=window.__tp||{};window.__tp[a]=1;"
              "c.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,clientX:r.left+r.width*.5,clientY:r.top+r.height*.45,pointerId:1}))}}}") % ",".join(map(str, taps))
        await pg.evaluate(fx(ease + js))
    elif name == "a9_goal":         # Potřebujeme milion lopat, jinak dál nepojedeme.
        ctx, pg = await site_mk(b, 31840)
        await pg.evaluate("()=>{Game.jump(60,.95)}"); await steps(pg, 240)
        await pg.evaluate("()=>{Game.flyTo(14,.85)}")
        await setfull(pg, '<div class="goal7" id="gc" style="top:560px;transform:scale(0)"><div class="n" id="gn">0</div><div class="l">lopat sněhu</div><div class="bar"><i id="gb"></i></div></div>'
                          '<div class="stop7" style="top:1040px"><span id="sp">Jinak stojíme</span></div>')
        js = (pop("gc", .15) + "{const u=Math.min(1,Math.max(0,(t-.25)/1.3)),e=1-Math.pow(1-u,3);document.getElementById('gn').textContent=Math.round(1000000*e).toLocaleString('cs-CZ');"
              "document.getElementById('gb').style.width=(e*100)+'%'}" + pop("sp", 1.55))
        await pg.evaluate(fx(ease + js))
        await pg.evaluate(ov('<div class="eb">Potřebujeme</div><div class="ttl">milion<br><y>lopat</y></div>'))
        cues = {T(1.49): ov('<div class="eb">jinak dál</div><div class="ttl huge"><y>nepojedeme</y></div>')}
    elif name == "a10_hero":        # Pět nejlepších kopáčů dostane odznak Horský záchranář.
        ctx, pg = await site_mk(b, 31840)
        await pg.evaluate("()=>{S.alpine=[String((occupant(%d)||{}).nick||'')];Game.refreshWagon();Game.jump(%d,.5)}" % (HW, HW)); await steps(pg, 240)
        await pg.evaluate("()=>{Game.flyTo(%d,.36)}" % HW)
        await setfull(pg, f'<div class="badge7" style="top:930px"><div class="card" id="bd"><div class="row">{SHIELD}<div><h4>Horský záchranář</h4><p>odznak, lyže a vlajka<br>na tvůj vagon</p></div></div></div></div>')
        await pg.evaluate(fx(ease + pop("bd", 1.0)))
        await pg.evaluate(ov('<div class="eb">Top 5 kopáčů</div><div class="ttl">dostane<br><y>odznak</y></div>'))
        cues = {T(1.3): ov('<div class="eb">Odznak</div><div class="ttl">Horský<br><y>záchranář</y></div>')}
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

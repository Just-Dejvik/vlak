# Díl 30: Lavina odkopaná za jeden den – milion lopat za 12 h 20 min, 314 kopáčů, top 5 Horských záchranářů,
# +160 nových, projeli jsme Marseille, do Barcelony 370 km, do zlatého vagonu chybí 87. Bez emoji.
# Začátky vět: 0, 1.14, 3.92, 7.13, 9.21, 13.38, 15.34, 16.25, 17.62, 18.75, 23.72, 27.23, 29.71, 32.85, 37.20, 38.58 | konec ≈ 41.6
import asyncio, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film, film2, film3, film4, film5, film6, film7, film12, film23, film24, film27, film28, film29
from playwright.async_api import async_playwright

ROOT = os.path.dirname(os.path.abspath(__file__))
ov, T, steps, fx, ease = film2.ov, film3.T, film3.steps, film4.fx, film4.ease
setfull, pop, fireworks = film5.setfull, film23.pop, film23.fireworks
REAL = json.load(open(os.path.join(ROOT, "data", "roster30.json")))
LIVE = json.load(open(os.path.join(ROOT, "data", "state30.json")))
N = 2913; N0 = 2753
TOP = [("_vasek.havlin_", 108299), ("vytiska.jirka", 101811), ("riderkoosam2013", 72638), ("_pivo_666", 64886), ("grobarcek", 60132)]
WAG = {x[1]: x[0] for x in REAL if x[1]}
TW = [WAG[n] for n, _ in TOP]
STATE = film24.ST % (N, N, json.dumps(film24.ROUTE2), "barcelona", json.dumps(LIVE["supporters"]))

LEN = {"b1_clear": 4.0, "b2_stats": 5.4, "b3_top": 9.65, "b4_reward": 5.05, "b5_new": 3.6, "b6_map": 5.7, "b7_gold": 4.45, "b8_end": 4.5}
ORDER = list(LEN)
EXTRA = film29.EXTRA + film28.EXTRA + r"""
.lb8{list-style:none;margin:0;padding:0;display:grid;gap:12px}
.lb8 li{display:flex;align-items:center;gap:20px;font:800 50px/1 IS,sans-serif;color:#1e2a33;opacity:.35;transition:none;padding:10px 14px;border-radius:24px}
.lb8 li.on{opacity:1;background:#fff2d6}
.lb8 .rk{flex:none;width:72px;height:72px;border-radius:50%;display:grid;place-items:center;font:900 44px/1 BS,sans-serif;color:#fff;background:#b8231d}
.lb8 .nm{flex:1;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.lb8 .sc{font:900 50px/1 BS,sans-serif;color:#2f6f9f}
"""

async def site_mk(b, n=N, alpine=True, gold=False):
    ctx, pg = await film6.mk(b)
    await pg.add_style_tag(content=film12.EXTRA + EXTRA)
    ev = dict(LIVE["coal"])
    await pg.route("**/api/coal*", lambda r: r.fulfill(body=json.dumps({"ev": ev, "active": False, "total": 1000003, "players": 314, "top": [list(x) for x in TOP], "mine": 0, "now": 0}), content_type="application/json"))
    await pg.evaluate("()=>{const f=document.getElementById('full');f.style.display='none';f.innerHTML=''}")
    roster = REAL + ([[3000, "jubilejni.vagon", {"coat": "#c98a12", "hat": "koruna", "pet": "pes", "item": "nic", "hair": "#6b3f22", "skin": "#f1c9a5"}]] if gold else [])
    await pg.evaluate(film2.TRAIN % (n, json.dumps(roster), "null"))
    await pg.evaluate(STATE)
    await pg.evaluate("([ev,al,g])=>{ev.doneAt=Date.now()-3600e3;S.coal=ev;S.heroes=%s;S.alpine=al;if(g)S.supporters=[...S.supporters,g];AVS.total=AVS.shown=1000003;Game.refreshWagon();Game.setStop(false);Game.setMountains(true)}" % json.dumps(LIVE["heroes"]),
                      [ev, [x for x, _ in TOP] if alpine else [], "jubilejni.vagon" if gold else None])
    await pg.evaluate(film3.NODRV)
    return ctx, pg

async def shot(name, b):
    L = LEN[name]; cues = {}
    if name == "b1_clear":         # Ty vole! Za jediný den jste celou lavinu odkopali!
        ctx, pg = await film29.scene_mk(b)
        await pg.evaluate("([n,d])=>SHOT(n,{d,dug:1})", [name, L])
        await film29.full(pg, '<canvas id="fw" width="1080" height="1920" style="position:absolute;inset:0"></canvas><div class="big2" id="tv" style="top:760px;font-size:200px">Ty vole!</div>')
        await pg.evaluate(fx(ease + "{const e=document.getElementById('tv');const q=t-.05;e.style.transform=`scale(${q<0?0:q<.25?B(q/.25)*1.06:q<1.05?1:Math.max(0,1-(q-1.05)/.15)})`}"
                             + fireworks([[.3, 260, 520, 45], [.7, 820, 430, 45], [1.2, 540, 330, 45], [1.9, 300, 600, 45], [2.4, 800, 560, 45], [3.0, 520, 420, 45]])))
        cues = {T(1.14): ov('<div class="eb">Za jediný den</div><div class="ttl">celá lavina<br><y>odkopaná!</y></div>')}
        await film.record(pg, name, L, cues=cues); await ctx.close(); return
    if name == "b6_map":           # Vlak je volný a už jsme projeli Marseille! Do Barcelony zbývá 370 km.
        ctx, pg = await film6.mk(b)
        await pg.add_style_tag(content=film12.EXTRA + EXTRA)
        MAP = (film7.MAP7.replace('__N__', str(N)).replace('__P__', str(N)).replace('__R__', json.dumps(film24.ROUTE2))
               .replace("S.vote={at:'berlin',deadline:'',options:[]}", "S.vote={at:'barcelona',deadline:'',options:[]};S.bonusKm=100"))
        await pg.evaluate(MAP)
        await pg.evaluate("()=>{const [x,y,w]=__fit(['lyon','marseille','barcelona'],1.3);__vb(x,y,w);window.__V0=[x,y,w]}")
        js = film27.mapjs(["lyon", "marseille", "barcelona"]).replace("const nm=['Paříž','Lyon','Marseille','Barcelona'];", "const nm=['Lyon','Marseille','Barcelona'];").replace("i==3?", "i==2?")
        # vlak za Marseille: P[0]=Lyon, P[1]=Marseille → posuneme výchozí bod na Marseille a podíl úseku do Barcelony
        js = js.replace("const f=.9735,cur=[P[0][0]+(P[1][0]-P[0][0])*f,P[0][1]+(P[1][1]-P[0][1])*f];",
                        "const f=%f,cur=[P[1][0]+(P[2][0]-P[1][0])*f,P[1][1]+(P[2][1]-P[1][1])*f];" % (52 / 422))
        js = js.replace("mk([cur,...P.slice(1)],", "mk([cur,...P.slice(2)],").replace("const done=mk([P[0],cur],", "const done=mk([P[0],P[1],cur],")
        js = js.replace("const L=Math.hypot(cur[0]-P[0][0],cur[1]-P[0][1]);", "const L=Math.hypot(P[1][0]-P[0][0],P[1][1]-P[0][1])+Math.hypot(cur[0]-P[1][0],cur[1]-P[1][1]);")
        await pg.evaluate(js)
        ring = "{const r=document.getElementById('trr');const k=(t%1.1)/1.1;r.setAttribute('r',__V0[2]/34*(1+k*1.5));r.style.opacity=1-k}"
        await pg.evaluate(fx(ease + ring + "{const d=[...document.querySelectorAll('#map polyline')][1];d.style.strokeDashoffset=__DL*(1-Math.min(1,t/1.3))}"
                             "{const [x,y,w]=__V0;const u=Math.min(1,t/5.5),e=u*u*(3-2*u);__vb(x+w*.04*e,y+w*.05*e,w*(1-.08*e))}"))
        await pg.evaluate(ov('<div class="eb">Vlak je volný</div><div class="ttl">projeli jsme<br><y>Marseille!</y></div>'))
        cues = {T(2.48): ov('<div class="eb">Do Barcelony zbývá</div><div class="ttl"><y>370 km</y></div>')}
        await film.record(pg, name, L, cues=cues); await ctx.close(); return

    if name == "b2_stats":         # Milion lopat za 12 h 20 min. Kopalo vás 314.
        ctx, pg = await site_mk(b)
        await pg.evaluate("()=>{Game.jump(40,.92)}"); await steps(pg, 220)
        await pg.evaluate("()=>{Game.flyTo(8,.85)}")
        await setfull(pg, '<div class="goal7" id="gc" style="top:560px;transform:scale(0)"><div class="n" id="gn">0</div><div class="l">lopat sněhu</div><div class="bar"><i id="gb"></i></div></div>'
                          '<div class="kh7" style="top:1010px"><div id="c1"><b>12 h 20 min</b></div><div id="c2"><b>314</b> kopáčů</div></div>')
        await pg.evaluate(fx(ease + pop("gc", .1) + "{const u=Math.min(1,Math.max(0,(t-.2)/2)),e=1-Math.pow(1-u,3);document.getElementById('gn').textContent=Math.round(1000003*e).toLocaleString('cs-CZ');document.getElementById('gb').style.width=(e*100)+'%'}"
                             + pop("c1", 1.4) + pop("c2", 3.25)))
        await pg.evaluate(ov('<div class="eb">Milion lopat za</div><div class="ttl"><y>12 h 20 min</y></div>'))
        cues = {T(3.21): ov('<div class="eb">Kopalo vás</div><div class="ttl"><y>314</y></div>')}
    elif name == "b3_top":         # Nejvíc lopat odházel Vašek Havlín… a Grobárček.
        ctx, pg = await site_mk(b)
        await pg.evaluate("()=>{Game.jump(%d,.5)}" % TW[0]); await steps(pg, 240)
        lis = "".join(f'<li id="l{i}"><span class="rk">{i + 1}</span><span class="nm">@{n}</span><span class="sc">{c:,}</span></li>'.replace(",", " ") for i, (n, c) in enumerate(TOP))
        await setfull(pg, f'<div class="kc7" id="lc" style="top:560px;padding:26px 30px;transform:scale(0)"><div class="kb7" style="color:#b8231d">Horští záchranáři</div><ol class="lb8">{lis}</ol></div>')
        starts = [0, 4.17, 6.13, 7.04, 8.41]
        js = pop("lc", .1) + "{const st=[%s];let k=0;st.forEach((s,i)=>{if(t>=s)k=i});for(let i=0;i<5;i++)document.getElementById('l'+i).classList.toggle('on',i<=k&&t>=0)}" % ",".join(map(str, starts))
        await pg.evaluate(fx(ease + js))
        await pg.evaluate(ov('<div class="eb">Nejvíc lopat odházel</div><div class="ttl">@_vasek.havlin_<br><y>108 299</y></div>'))
        cues = {T(.15): "()=>{Game.flyTo(%d,.42)}" % TW[0]}
        for i, s in enumerate(starts[1:], 1):
            cues[T(s)] = "()=>{Game.flyTo(%d,.42)}" % TW[i]
        cues[T(4.2)] = ov('<div class="eb">Hned za ním</div><div class="ttl">@vytiska.jirka<br><y>101 811</y></div>')
        cues[T(6.16)] = ov('<div class="eb">Třetí</div><div class="ttl">@riderkoosam2013<br><y>72 638</y></div>')
        cues[T(7.07)] = ov('<div class="eb">Čtvrtý</div><div class="ttl">@_pivo_666<br><y>64 886</y></div>')
        cues[T(8.44)] = ov('<div class="eb">Pátý</div><div class="ttl">@grobarcek<br><y>60 132</y></div>')
    elif name == "b4_reward":      # Těchto pět dostává odznak Horský záchranář, lyže a vlajku na vagón.
        ctx, pg = await site_mk(b)
        await pg.evaluate("()=>{Game.jump(%d,.6)}" % TW[0]); await steps(pg, 240)
        await pg.evaluate("()=>{Game.flyTo(%d,.52)}" % TW[0])
        await setfull(pg, f'<div class="badge7" style="top:930px"><div class="card" id="bd"><div class="row">{film29.SHIELD}<div><h4>Horský záchranář</h4><p>odznak, lyže a vlajka<br>na vagonu</p></div></div></div></div>')
        await pg.evaluate(fx(ease + pop("bd", .5)))
        await pg.evaluate(ov('<div class="eb">Těchto pět dostává</div><div class="ttl">Horský<br><y>záchranář</y></div>'))
        cues = {T(2.77): ov('<div class="eb">Odznak, lyže</div><div class="ttl">a vlajku<br><y>na vagon</y></div>')}
    elif name == "b5_new":         # A během laviny k nám nastoupilo dalších 160 lidí.
        ctx, pg = await site_mk(b, n=N - 5)
        await pg.evaluate("()=>Game.jump(%d,.55)" % (N - 5)); await steps(pg, 220)
        await setfull(pg, '<div class="kc7" style="top:600px"><div class="kn7"><span id="cn">+0</span><small>nových během laviny</small></div></div>')
        adds = [.7, 1.3, 1.9, 2.5, 3.1]
        js = "{const u=Math.min(1,Math.max(0,(t-.2)/2.4)),e=1-Math.pow(1-u,3);document.getElementById('cn').textContent='+'+Math.round(160*e)}" + \
             "{const n=%d+[%s].filter(a=>t>=a).length;if(window.__n30!==n){window.__n30=n;Game.setN(n);Game.flyTo(n,.55)}}" % (N - 5, ",".join(map(str, adds)))
        await pg.evaluate(fx(ease + js))
        await pg.evaluate(ov('<div class="eb">Během laviny</div><div class="ttl">nastoupilo<br><y>dalších 160</y></div>'))
    elif name == "b7_gold":        # A do jubilejního zlatého vagónu chybí už jen 87 lidí!
        ctx, pg = await site_mk(b, n=3000, gold=True)
        await pg.evaluate("()=>Game.jump(%d,.7)" % 2994); await steps(pg, 240)
        await pg.evaluate("()=>Game.flyTo(3000,.42)")
        await setfull(pg, '<canvas id="fw" width="1080" height="1920"></canvas><div class="kc7" id="pc" style="top:600px;transform:scale(0)"><div class="kb7">Cesta k zlatému vagonu</div>'
                          '<div class="row7" style="margin-top:0;color:#1e2a33;font-size:64px"><span><b style="color:#2f6f9f">2 913</b></span><span><b>3 000</b></span></div>'
                          '<div class="prog7"><i id="pb"></i></div><div class="row7"><span>už nás je</span><span>chybí <b>87</b></span></div></div>')
        await pg.evaluate(fx(ease + pop("pc", .1) + "{const u=Math.min(1,Math.max(0,(t-.3)/1.4)),e=1-Math.pow(1-u,3);document.getElementById('pb').style.width=(e*97.1)+'%'}"
                             + fireworks([[2.6, 300, 1300, 45], [3.2, 800, 1250, 45]])))
        await pg.evaluate(ov('<div class="eb">Do zlatého vagonu</div><div class="ttl">chybí už jen<br><y>87 lidí!</y></div>'))
    elif name == "b8_end":         # Dej follow a nastup, odkaz na web je v biu!
        ctx, pg = await site_mk(b)
        await pg.evaluate("()=>Game.jump(0,.62)"); await steps(pg, 220)
        await setfull(pg, '<canvas id="fw" width="1080" height="1920"></canvas><div class="kp7" style="top:1000px"><span id="fb" style="background:#2f6f9f;color:#fff">Sledovat @vlak.followeru</span></div>')
        await pg.evaluate(fx(ease + pop("fb", .2) + fireworks([[.3, 300, 480, 45], [1.0, 800, 400, 45], [1.7, 540, 330, 45], [2.6, 280, 420, 45]])))
        await pg.evaluate(ov('<div class="eb">@vlak.followeru</div><div class="ttl">Dej follow<br><y>a nastup!</y></div>'))
        cues = {T(1.38): ov('<div class="eb">Odkaz na web</div><div class="ttl">je v <y>biu</y></div>')}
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

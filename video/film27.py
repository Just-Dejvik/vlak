# Díl 27: Vlak zachráněn! 80 000 tahů za 43 minut, top 5, objížďka přes hory, +241 cestujících, Lyon, 781 km do Barcelony.
# Bez emoji (uživatel nechce „xiaomi“ emoji) – jen text a vlastní grafika.
import asyncio, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film, film2, film3, film4, film5, film6, film7, film12, film21, film23, film24, film26
from playwright.async_api import async_playwright

ROOT = os.path.dirname(os.path.abspath(__file__))
ov, T, steps, fx, ease = film2.ov, film3.T, film3.steps, film4.fx, film4.ease
setfull = film5.setfull
fireworks, pop = film23.fireworks, film23.pop
REAL = json.load(open(os.path.join(ROOT, "data", "roster27.json")))
N0 = 2261; N = 2502      # cestujících při pádu / teď
TOP = [("matmoravcik34", 7048, 198), ("dostty_12", 6612, 1217), ("_pivo_666", 4243, 1952), ("s_kindlovaaa", 3760, 898), ("gigi._.jasmi", 3677, 2102)]
EV = dict(film26.EV, peakAt=N0)
STATE = film24.ST % (N, N, json.dumps(film24.ROUTE2), "barcelona", json.dumps(film12.SUP))
EXTRA = r"""
#fw{position:absolute;left:0;top:0;width:1080px;height:1920px}
.plate,.lbl,#coalPill{display:none!important}
.big{position:absolute;left:0;right:0;text-align:center;font:900 200px/.92 BS,sans-serif;color:#ffd23f;-webkit-text-stroke:14px #13324a;paint-order:stroke fill;transform:scale(0);text-transform:uppercase}
.kc7{position:absolute;left:90px;right:90px;background:rgba(255,255,255,.96);border-radius:40px;box-shadow:0 24px 60px rgba(10,30,50,.35);padding:34px 40px;color:#1e2a33}
.kn7{font:900 230px/.9 BS,sans-serif;color:#2f6f9f;text-align:center;letter-spacing:-.01em}
.kn7 small{display:block;font:800 58px/1 IS,sans-serif;color:#5b6b78;margin-top:14px;letter-spacing:.02em}
.kh7{position:absolute;left:0;right:0;top:940px;display:flex;justify-content:center;gap:26px}
.kh7 div{background:#13324a;color:#fff;border-radius:999px;padding:22px 38px;font:800 54px/1 IS,sans-serif;box-shadow:0 12px 30px rgba(0,0,0,.3);transform:scale(0)}
.kh7 b{color:#ffd23f}
.kl7{list-style:none;margin:0;padding:0;display:grid;gap:14px}
.kl7 li{display:flex;align-items:center;gap:22px;font:800 52px/1 IS,sans-serif;opacity:0;transform:translateX(-60px)}
.kl7 .kr7{flex:none;width:76px;height:76px;border-radius:50%;display:grid;place-items:center;font:900 46px/1 BS,sans-serif;color:#fff;background:#2f6f9f}
.kl7 li:first-child .kr7{background:linear-gradient(135deg,#ffe07a,#d39a1c);color:#5a3a08}
.kl7 .km7{flex:1;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.kl7 .ks7{font:900 54px/1 BS,sans-serif;color:#cf4630}
.kb7{font:800 40px/1 IS,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:#b8860b;margin-bottom:22px;text-align:center}
.kp7{position:absolute;left:0;right:0;text-align:center}
.kp7 span{display:inline-block;background:#fff;border-radius:999px;padding:22px 44px;font:800 58px/1 IS,sans-serif;color:#1e2a33;box-shadow:0 14px 34px rgba(0,0,0,.28);transform:scale(0)}
.kp7 b{color:#cf4630}
"""
# začátky vět: 0, 1.27, 2.97, 7.48, 13.24, 18.18, 22.47, 24.88, 28.28, 29.34, 30.84 | konec 33.94
LEN = {"k1_saved": 3.1, "k2_stats": 4.6, "k3_top5": 5.85, "k4_mount": 5.05, "k5_new": 4.4, "k6_lyon": 2.5, "k7_km": 3.5, "k8_end": 5.8}

async def site_mk(b, shown, done=False, heroes=True):
    ctx, pg = await film6.mk(b)
    await pg.add_style_tag(content=film12.EXTRA + EXTRA)
    ev = dict(EV, done=done)
    await pg.route("**/api/coal*", lambda r: r.fulfill(body=json.dumps({"ev": ev, "active": not done, "total": shown, "players": 57, "top": [[n, c] for n, c, _ in TOP], "mine": 0, "now": 0}), content_type="application/json"))
    await pg.evaluate("()=>{const f=document.getElementById('full');f.style.display='none';f.innerHTML=''}")
    await pg.evaluate(film2.TRAIN % (N, json.dumps(REAL), "null"))
    await pg.evaluate(STATE)
    await pg.evaluate("([ev,h,sh])=>{S.coal=ev;S.heroes=h;RS.total=RS.shown=sh;Game.refreshWagon()}", [ev, [n for n, _, _ in TOP] if heroes else [], shown])
    await pg.evaluate(film3.NODRV)
    return ctx, pg

def mapjs(pts_ids):
    return """()=>{const svg=document.getElementById('map');const ns='http://www.w3.org/2000/svg';const ids=%s;const P=ids.map(__P);const w=__V0[2];
      const mk=(pts,col,wd,dash)=>{const p=document.createElementNS(ns,'polyline');p.setAttribute('points',pts.map(q=>q.join(',')).join(' '));p.setAttribute('fill','none');p.setAttribute('stroke',col);p.setAttribute('stroke-width',wd);p.setAttribute('stroke-linecap','round');p.setAttribute('stroke-linejoin','round');if(dash)p.setAttribute('stroke-dasharray',dash);svg.appendChild(p);return p};
      // pozice vlaku: 97 %% cesty Paříž → Lyon
      const f=.9735,cur=[P[0][0]+(P[1][0]-P[0][0])*f,P[0][1]+(P[1][1]-P[0][1])*f];
      mk([cur,...P.slice(1)],'#e2453c',w/120,`${w/45} ${w/70}`);const done=mk([P[0],cur],'#2f6f9f',w/85);
      const L=Math.hypot(cur[0]-P[0][0],cur[1]-P[0][1]);done.style.strokeDasharray=L;done.style.strokeDashoffset=L;window.__DL=L;
      const nm=['Paříž','Lyon','Marseille','Barcelona'];P.forEach((q,i)=>{const c=document.createElementNS(ns,'circle');c.setAttribute('cx',q[0]);c.setAttribute('cy',q[1]);c.setAttribute('r',w/(i==3?55:75));c.setAttribute('fill',i==3?'#ffd23f':'#fff');c.setAttribute('stroke','#13324a');c.setAttribute('stroke-width',w/260);svg.appendChild(c);
        const tx=document.createElementNS(ns,'text');tx.setAttribute('x',q[0]+w/30);tx.setAttribute('y',q[1]+w/90);tx.setAttribute('font-size',w/(i==3?15:19));tx.setAttribute('font-weight','900');tx.setAttribute('font-family','IS,sans-serif');tx.setAttribute('fill','#13324a');tx.setAttribute('stroke','#fff');tx.setAttribute('stroke-width',w/170);tx.setAttribute('paint-order','stroke');tx.textContent=nm[i];svg.appendChild(tx)});
      const g=document.createElementNS(ns,'g');g.id='trn';g.setAttribute('transform',`translate(${cur[0]},${cur[1]})`);g.innerHTML=`<circle r="${w/34}" fill="#2f6f9f" stroke="#fff" stroke-width="${w/160}"/><circle id="trr" r="${w/34}" fill="none" stroke="#2f6f9f" stroke-width="${w/220}"/>`;svg.appendChild(g);window.__CUR=cur}""" % json.dumps(pts_ids)

async def shot(name, b):
    L = LEN[name]; cues = {}
    if name == "k4_mount":   # objížďka přes hory – scéna z bridge.html
        ctx, pg = await film21.mk(b)
        await pg.evaluate("([n,d])=>SHOT(n,{d})", ["e_detour", L])
        await pg.evaluate(ov('<div class="eb">Most je pryč</div><div class="ttl">Objížďka<br><y>přes hory</y></div>'))
        cues = {T(2.6): ov('<div class="eb">Míříme dál</div><div class="ttl">do<br><y>Barcelony</y></div>')}
        await film.record(pg, name, L, cues=cues); await ctx.close(); return
    if name in ("k6_lyon", "k7_km"):
        ctx, pg = await film6.mk(b)
        await pg.add_style_tag(content=film12.EXTRA + EXTRA)
        MAP = (film7.MAP7.replace('__N__', str(N)).replace('__P__', str(N)).replace('__R__', json.dumps(film24.ROUTE))
               .replace("S.vote={at:'berlin',deadline:'',options:[]}", "S.vote={at:'pariz',deadline:'',options:[]};S.bonusKm=100"))
        await pg.evaluate(MAP)
        await pg.evaluate("()=>{const [x,y,w]=__fit(['pariz','lyon','marseille','barcelona'],1.25);__vb(x,y,w);window.__V0=[x,y,w]}")
        await pg.evaluate(mapjs(["pariz", "lyon", "marseille", "barcelona"]))
        ring = "{const r=document.getElementById('trr');const k=(t%1.1)/1.1;r.setAttribute('r',__V0[2]/34*(1+k*1.5));r.style.opacity=1-k}"
        if name == "k6_lyon":  # A do Lyonu už nám chybí jen kousek. – přiblížení k Lyonu
            js = ring + "{const d=[...document.querySelectorAll('#map polyline')][1];d.style.strokeDashoffset=0;const [x,y,w]=__V0;const A=__P('lyon'),B=__P('pariz');const C=[A[0]+(B[0]-A[0])*.3,A[1]+(B[1]-A[1])*.3];const u=Math.min(1,t/1.6),e=u*u*(3-2*u);__vb(x+(C[0]-x)*e,y+(C[1]-y)*e,w*(1-e*.4))}"
            await pg.evaluate(fx(ease + js))
            await pg.evaluate(ov('<div class="eb">Už skoro</div><div class="ttl">v <y>Lyonu</y></div>'))
        else:                  # Do Barcelony zbývá 781 km.
            js = ring + "{const d=[...document.querySelectorAll('#map polyline')][1];d.style.strokeDashoffset=__DL*(1-Math.min(1,t/1.2))}"
            await pg.evaluate(fx(ease + js))
            await pg.evaluate(ov('<div class="eb">Paříž – Lyon – Marseille</div><div class="ttl">Do Barcelony<br><y>781 km</y></div>'))
        await film.record(pg, name, L, cues=cues); await ctx.close(); return

    if name == "k1_saved":     # Dokázali jste to! Vlak je zachráněný!
        ctx, pg = await site_mk(b, 60000)
        await pg.evaluate("()=>Game.rescueView(true)"); await steps(pg, 240)
        await setfull(pg, '<canvas id="fw" width="1080" height="1920"></canvas><div class="big" id="bg" style="top:900px;font-size:170px">Zachráněn!</div>')
        await pg.evaluate(fx(ease + "{RS.shown=60000+Math.min(1,t/1.6)*19500}" + pop("bg", 1.25) + fireworks([[1.0, 280, 520, 45], [1.35, 800, 430, 0], [1.75, 540, 330, 50], [2.2, 300, 380, 0], [2.5, 820, 560, 45]])))
        await pg.evaluate(ov('<div class="eb">Dokázali jste to!</div><div class="ttl">Vlak je<br><y>venku!</y></div>'))
    elif name == "k2_stats":   # Za pouhých 43 minut jste ho vytáhli 80 000 tahy.
        ctx, pg = await site_mk(b, 80012, done=True)
        await pg.evaluate("()=>{Game.jump(3,.9)}"); await steps(pg, 220)
        await setfull(pg, '<div style="position:absolute;inset:0;background:rgba(19,50,74,.35)"></div><div class="kc7" style="top:560px"><div class="kn7"><span id="cn">0</span><small>tahů za lano</small></div></div>'
                      '<div class="kh7"><div id="c1"><b>43</b> minut</div><div id="c2"><b>57</b> tahačů</div></div>')
        js = ease + "{const u=Math.min(1,Math.max(0,(t-.2)/2.2)),e=1-Math.pow(1-u,3);document.getElementById('cn').textContent=Math.round(80012*e).toLocaleString('cs-CZ')}" + pop("c1", 1.05) + pop("c2", 2.4)
        await pg.evaluate(fx(js))
        await pg.evaluate(ov('<div class="eb">Rekord</div><div class="ttl">Za pouhých<br><y>43 minut</y></div>'))
    elif name == "k3_top5":    # Pět nejlepších tahačů dostává medaili Hrdina záchrany a modré majáky.
        ctx, pg = await site_mk(b, 80012, done=True)
        await pg.evaluate("()=>{Game.jump(%d,.62)}" % TOP[0][2]); await steps(pg, 220)
        lis = "".join(f'<li id="l{i}"><span class="kr7">{i + 1}</span><span class="km7">@{n}</span><span class="ks7">{c:,}</span></li>'.replace(",", " ") for i, (n, c, _) in enumerate(TOP))
        await setfull(pg, f'<div class="kc7" style="top:590px;padding:30px 40px"><div class="kb7">Hrdinové záchrany</div><ol class="kl7">{lis}</ol></div>')
        js = ease + "".join("{const k=t-%f,e=document.getElementById('l%d');const u=Math.min(1,Math.max(0,k/.3));e.style.opacity=u;e.style.transform=`translateX(${(1-u)*-60}px)`}" % (.15 + i * .22, i) for i in range(5)) + \
            "{const c=document.querySelector('.kc7');const k=t-2.6;c.style.opacity=k<0?1:Math.max(0,1-k/.3);c.style.transform=`translateY(${k<0?0:-k*120}px)`}"
        await pg.evaluate(fx(js))
        await pg.evaluate(ov('<div class="eb">Top 5 tahačů</div><div class="ttl">Medaile<br><y>Hrdina záchrany</y></div>'))
        cues = {T(2.7): "()=>{Game.flyTo(%d,.5)}" % TOP[0][2], T(3.0): ov('<div class="eb">@%s</div><div class="ttl">Modré<br><y>majáky</y></div>' % TOP[0][0])}
    elif name == "k5_new":     # Od pádu z mostu k nám nastoupilo dalších 241 lidí!
        ctx, pg = await site_mk(b, 80012, done=True, heroes=False)
        await pg.evaluate("()=>{Game.setStop(false);Game.setN(%d);Game.jump(%d,.55)}" % (N - 4, N - 4)); await steps(pg, 220)
        await setfull(pg, '<div class="kc7" style="top:560px"><div class="kn7">+<span id="cn">0</span><small>nových cestujících</small></div></div>')
        adds = [1.0, 1.7, 2.4, 3.1]
        js = ease + "{const u=Math.min(1,Math.max(0,(t-.2)/2.4)),e=1-Math.pow(1-u,3);document.getElementById('cn').textContent=Math.round(241*e)}" + \
            "{const n=%d+[%s].filter(a=>t>=a).length;if(window.__n27!==n){window.__n27=n;Game.setN(n);Game.flyTo(n,.55)}}" % (N - 4, ",".join(map(str, adds)))
        await pg.evaluate(fx(js))
        await pg.evaluate(ov('<div class="eb">Od pádu z mostu</div><div class="ttl">nastoupilo<br><y>dalších 241</y></div>'))
    elif name == "k8_end":     # Chceš být u toho? Dej follow a nastup, odkaz na web je v biu!
        ctx, pg = await site_mk(b, 80012, done=True, heroes=False)
        await pg.evaluate("()=>{Game.setStop(false);Game.flyTo(0,.6)}"); await steps(pg, 220)
        await pg.evaluate(ov('<div class="eb">Chceš být</div><div class="ttl"><y>u toho?</y></div>'))
        await setfull(pg, '<canvas id="fw" width="1080" height="1920"></canvas><div class="kp7" style="top:1000px"><span id="fb" style="background:#2f6f9f;color:#fff">Sledovat @vlak.followeru</span></div>')
        await pg.evaluate(fx(ease + pop("fb", 1.1) + fireworks([[1.2, 300, 480, 45], [1.9, 800, 400, 0], [2.6, 540, 330, 50]])))
        cues = {T(1.06): ov('<div class="eb">@vlak.followeru</div><div class="ttl">Dej follow<br><y>a nastup!</y></div>'), T(2.56): ov('<div class="eb">Odkaz na web</div><div class="ttl">je v <y>biu</y></div>')}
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

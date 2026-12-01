# Díl 24: Výsledek hlasování – Barcelona vyhrála (97 : 36 : 21), vlak vyráží z Paříže přes Lyon a Marseille k moři.
import asyncio, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film, film2, film3, film4, film5, film6, film7, film12, film23
from playwright.async_api import async_playwright

ROOT = os.path.dirname(os.path.abspath(__file__))
ov, T, steps, fx, ease = film2.ov, film3.T, film3.steps, film4.fx, film4.ease
setfull = film5.setfull
fireworks, confetti, pop = film23.fireworks, film23.confetti, film23.pop
REAL = json.load(open(os.path.join(ROOT, "data", "roster24.json")))
N = max(e[0] for e in REAL)
ROUTE = film12.ROUTE
ROUTE2 = ROUTE + ["lyon", "marseille", "barcelona"]
SUP = film12.SUP
ST = ("()=>{ONLINE=true;S.kmPerPassenger=1;S.followers=%d;S.peak=%d;S.bonusKm=100;S.route=%s;S.vote={at:'%s',deadline:'',options:[]};S.supporters=%s;renderHud()}")
STATE_P = ST % (N, N, json.dumps(ROUTE), "pariz", json.dumps(SUP))        # stojíme v Paříži
STATE_B = ST % (N, N, json.dumps(ROUTE2), "barcelona", json.dumps(SUP))   # jedeme na Barcelonu
MAP = (film7.MAP7.replace('__N__', str(N)).replace('__P__', str(N)).replace('__R__', json.dumps(ROUTE))
       .replace("S.vote={at:'berlin',deadline:'',options:[]}", "S.vote={at:'pariz',deadline:'',options:[]};S.bonusKm=100"))

EXTRA = r"""
#fw{position:absolute;left:0;top:0;width:1080px;height:1920px}
.big{position:absolute;left:0;right:0;text-align:center;font:900 190px/.95 BS,sans-serif;color:#ffd23f;-webkit-text-stroke:14px #13324a;paint-order:stroke fill;transform:scale(0)}
.cf{position:fixed;top:-40px;width:22px;height:34px;z-index:69;border-radius:4px}
.stamp{position:absolute;left:0;right:0;top:1080px;text-align:center}
.stamp span{display:inline-block;font:900 120px/1 BS,sans-serif;color:#fff;background:#c0302a;border:10px solid #fff;border-radius:30px;padding:24px 50px;box-shadow:0 18px 40px rgba(0,0,0,.35);text-transform:uppercase;transform:scale(0) rotate(-8deg)}
.bars{position:absolute;left:0;right:0;top:0;height:1920px;background:linear-gradient(#3f8fd6,#8cc6ef 60%,#dff0fa)}
.bar{position:absolute;bottom:310px;width:270px;border-radius:26px 26px 10px 10px;box-shadow:0 18px 40px rgba(10,30,60,.28);overflow:hidden}
.bar i{position:absolute;inset:0;background:repeating-linear-gradient(90deg,rgba(255,255,255,.16) 0 30px,rgba(255,255,255,0) 30px 60px)}
.bnum{position:absolute;width:270px;text-align:center;font:900 120px/1 BS,sans-serif;color:#fff;-webkit-text-stroke:9px #13324a;paint-order:stroke fill}
.blab{position:absolute;bottom:130px;width:270px;text-align:center;font:900 64px/1 BS,sans-serif;color:#13324a;text-transform:uppercase}
.blab .f{display:block;font-size:96px;margin-bottom:10px}
.crown{position:absolute;width:270px;text-align:center;font-size:130px;transform:scale(0)}
.flash{position:absolute;inset:0;background:#fff7d6;opacity:0;pointer-events:none}
.strip{position:absolute;left:50px;right:50px;top:1300px;background:#fff;border-radius:34px;padding:30px 26px;box-shadow:0 16px 40px rgba(0,0,0,.3);display:flex;justify-content:space-between;align-items:center}
.strip .st{display:flex;flex-direction:column;align-items:center;gap:12px;font:800 40px/1 IS,sans-serif;color:#9aa6b2;width:200px}
.strip .st b{width:46px;height:46px;border-radius:50%;background:#d6dde4;display:block}
.strip .ln{flex:1;height:10px;border-radius:5px;background:#d6dde4;margin-top:-52px;position:relative;overflow:hidden}
.strip .ln u{position:absolute;left:0;top:0;bottom:0;width:0;background:#e2453c}
.plus{position:absolute;left:0;right:0;text-align:center;font:900 110px/1 BS,sans-serif;color:#ffd23f;-webkit-text-stroke:10px #13324a;paint-order:stroke fill;opacity:0}
.tick{position:absolute;left:0;right:0;top:1330px;text-align:center}
.tick span{display:inline-block;background:#fff;border-radius:30px;padding:22px 40px;font:800 60px/1 IS,sans-serif;color:#1e2a33;box-shadow:0 12px 30px rgba(0,0,0,.25)}
.tick b{color:#cf4630}
"""

# délky záběrů podle hlasu (začátky vět: 0, 3.48, 10.53, 12.76, 15.91, 19.52, 23.08, 25.11, konec 29.8)
LEN = {"y1_intro": 3.6, "y2_bars": 7.15, "y3_win": 2.35, "y4_depart": 3.25, "y5_map": 3.75, "y6_km": 3.7, "y7_sea": 2.15, "y8_end": 4.8}
VOTES = [("rim", "🇮🇹", "Řím", 21, "#2f8a4a"), ("londyn", "🇬🇧", "Londýn", 36, "#2f6f9f"), ("barcelona", "🇪🇸", "Barcelona", 97, "#d4303a")]

async def mk(b):
    ctx, pg = await film6.mk(b)
    await pg.add_style_tag(content=film12.EXTRA + EXTRA + "#coalPill{display:none!important}")
    await pg.evaluate(STATE_P)
    return ctx, pg

async def train(pg, state=STATE_P):
    await pg.evaluate("()=>{const f=document.getElementById('full');f.style.display='none';f.innerHTML=''}")
    await pg.evaluate(film2.TRAIN % (N, json.dumps(REAL), "null"))
    await pg.evaluate(state)
    await pg.evaluate(film3.NODRV)

def bars_js(t_r, t_l, t_b0, t_b1):
    """Sloupce rostou; Barcelona nejdřív váhavě (napětí), pak vystřelí na 97."""
    return ease + r"""{const H=%f;
const grow=(id,v,t0,d)=>{const k=t-t0;const u=k<0?0:Math.min(1,k/d);const e=1-Math.pow(1-u,3);const val=Math.round(v*e);
  const b=document.getElementById('b'+id),n=document.getElementById('n'+id);b.style.height=(18+val*H)+'px';n.style.bottom=(330+18+val*H)+'px';n.textContent=val;n.style.opacity=k<0?0:1;return val};
grow('rim',21,%f,.9);grow('londyn',36,%f,1.0);
{const k0=t-%f,k1=t-%f;let v;if(k1<0){v=k0<0?0:Math.min(38,k0*30)+Math.sin(k0*40)*.6;}else{const u=Math.min(1,k1/.55);v=38+(97-38)*(1-Math.pow(1-u,4));}
 v=Math.max(0,v);const b=document.getElementById('bbarcelona'),n=document.getElementById('nbarcelona');b.style.height=(18+v*H)+'px';n.style.bottom=(330+18+v*H)+'px';n.textContent=Math.round(v);n.style.opacity=k0<0?0:1;
 n.style.transform=`scale(${k1<0?1:1+.35*Math.max(0,1-k1*2.5)})`;
 const c=document.getElementById('crown');c.style.bottom=(330+18+v*H+120)+'px';c.style.transform=`scale(${k1<.35?0:(k1<.65?B((k1-.35)/.3):1+.05*Math.sin(k1*5))})`;
 const fl=document.getElementById('flash');fl.style.opacity=k1<0?0:Math.max(0,.85-k1*2.2);
 document.querySelectorAll('.bar.lose').forEach(e=>e.style.filter=k1<.3?'none':`saturate(${Math.max(.35,1-(k1-.3)*1.5)}) brightness(${Math.max(.85,1-(k1-.3)*.3)})`)}}""" % (680 / 97, t_r, t_l, t_b0, t_b1)

async def shot(name, b):
    ctx, pg = await mk(b)
    L = LEN[name]
    cues = {}
    if name == "y1_intro":     # Hlasování skončilo! Kam pojede vlak z Paříže?
        await train(pg)
        await pg.evaluate("()=>{Game.setStop(true,'pariz','Paříž');Game.flyTo(0,.8);Game.setShift(-.12)}"); await steps(pg, 220)
        await setfull(pg, '<div class="stamp"><span id="sp">🗳️ Hlasování skončilo!</span></div>')
        await pg.evaluate(fx(ease + "{const q=t-.15,e=document.getElementById('sp');e.style.transform=`scale(${q<0?0:(q<.28?2.2-1.2*B(q/.28):1)}) rotate(-6deg)`;e.style.opacity=q<0?0:1}"))
        await pg.evaluate(ov('<div class="eb">Paříž 🗼</div><div class="ttl">Výsledky<br><y>hlasování!</y></div>'))
        cues = {0: "()=>{Game.flyTo(0,.58)}", T(1.66): ov('<div class="eb">Kam pojede vlak</div><div class="ttl">z Paříže?<br><y>🤔</y></div>')}
    elif name == "y2_bars":    # Řím 21… Londýn 36… A Barcelona… 97!
        cols = "".join(
            f'<div class="bar{"" if k == "barcelona" else " lose"}" id="b{k}" style="left:{75 + i * 330}px;height:18px;background:{c}"><i></i></div>'
            f'<div class="bnum" id="n{k}" style="left:{75 + i * 330}px;bottom:348px;opacity:0">0</div>'
            f'<div class="blab" style="left:{75 + i * 330}px"><span class="f">{f}</span>{nm}</div>' for i, (k, f, nm, v, c) in enumerate(VOTES))
        await setfull(pg, '<div class="bars"></div>' + cols + f'<div class="crown" id="crown" style="left:{75 + 2 * 330}px">👑</div><div class="flash" id="flash"></div><canvas id="fw" width="1080" height="1920"></canvas>'
                      + confetti(5.6, n=110, seed=5)[0].replace("#1f4fa8", "#d4303a").replace("#3f8a5c", "#ffc93a"))
        h, cj = confetti(5.6, n=110, seed=5)
        js = bars_js(.15, 2.42, 4.25, 5.42) + cj + fireworks([[4.95, 280, 520, 45], [5.25, 820, 420, 0], [5.7, 540, 300, 50], [6.1, 300, 380, 0]])
        await pg.evaluate(fx(js))
        await pg.evaluate(ov('<div class="eb">Hlasy z komentářů 💬</div><div class="ttl">Kam<br><y>pojedeme?</y></div>'))
        cues = {T(4.2): ov('<div class="eb">A Barcelona…</div><div class="ttl huge"><y>🥁 …</y></div>'),
                T(5.42): ov('<div class="eb">Vítěz! 🏆</div><div class="ttl huge"><y>Barcelona!</y></div>')}
    elif name == "y3_win":     # Barcelona drtivě vyhrála!
        await train(pg)
        await pg.evaluate("()=>{Game.setStop(true,'pariz','Paříž');Game.flyTo(0,.75);Game.setShift(-.13)}"); await steps(pg, 220)
        h, cj = confetti(.1, n=110, seed=9)
        h = h.replace("#1f4fa8", "#d4303a").replace("#3f8a5c", "#ffc93a").replace("#e24a7a", "#d4303a")
        await setfull(pg, '<canvas id="fw" width="1080" height="1920"></canvas><div class="big" id="bg" style="top:1040px;font-size:170px">🇪🇸<br>Barcelona!</div>' + h)
        js = ease + fireworks([[0.0, 300, 520, 45], [.3, 800, 420, 0], [.7, 540, 300, 50], [1.2, 260, 380, 0], [1.5, 840, 560, 45]]) + pop("bg", .1) + cj
        await pg.evaluate(fx(js))
        await pg.evaluate(ov('<div class="eb">97 hlasů 🔥</div><div class="ttl">Drtivě<br><y>vyhrála!</y></div>'))
        cues = {0: "()=>{Game.flyTo(0,.5)}"}
    elif name == "y4_depart":  # Vlak teď vyráží přes Lyon a Marseille až k moři.
        await train(pg, STATE_B)
        await pg.evaluate("()=>{Game.setStop(false);Game.flyTo(0,.62);Game.setShift(-.1)}"); await steps(pg, 220)
        stops = [("Paříž", "#e2453c"), ("Lyon", ""), ("Marseille", ""), ("Barcelona", "")]
        html = '<div class="strip">' + "".join(
            (f'<div class="ln"><u id="l{i}"></u></div>' if i else "") + f'<div class="st" id="s{i}"><b></b>{n}</div>' for i, (n, _) in enumerate(stops)) + "</div>"
        await setfull(pg, html)
        times = [0, 1.05, 1.75, 2.45]
        js = ease + "".join(
            "{const k=t-%f,s=document.getElementById('s%d');const on=k>=0;s.style.color=on?'#1e2a33':'#9aa6b2';s.querySelector('b').style.background=on?'%s':'#d6dde4';"
            "s.querySelector('b').style.transform=`scale(${on&&k<.3?1+.5*Math.sin(k/.3*Math.PI):1})`;%s}"
            % (tt, i, "#ffc93a" if i == 3 else "#e2453c",
               ("const l=document.getElementById('l%d');l.style.width=(Math.max(0,Math.min(1,(t-%f)/(%f)))*100)+'%%';" % (i, times[i - 1] + .1, max(.2, tt - times[i - 1] - .1))) if i else "")
            for i, tt in enumerate(times))
        await pg.evaluate(fx(js))
        await pg.evaluate(ov('<div class="eb">Další cíl: Barcelona 🇪🇸</div><div class="ttl">Vlak<br><y>vyráží!</y> 🚂</div>'))
        cues = {0: "()=>{Game.flyTo(0,.45)}", T(1.9): ov('<div class="eb">Přes Lyon a Marseille</div><div class="ttl">Až<br><y>k moři!</y> 🌊</div>')}
    elif name in ("y5_map", "y7_sea"):   # Do Barcelony je to 1 259 km. / Chceš být ve vlaku, až dorazí k moři?
        await pg.evaluate(MAP)
        await pg.evaluate("()=>{const [x,y,w]=__fit(['pariz','lyon','marseille','barcelona'],1.25);__vb(x,y,w);window.__V0=[x,y,w]}")
        # naplánovaná trasa: animovaně kreslená čára + špendlík Barcelony
        await pg.evaluate("""()=>{const svg=document.getElementById('map');const ns='http://www.w3.org/2000/svg';const ids=['pariz','lyon','marseille','barcelona'];
          const pts=ids.map(__P);const w=__V0[2];const p=document.createElementNS(ns,'polyline');p.setAttribute('points',pts.map(q=>q.join(',')).join(' '));
          p.setAttribute('fill','none');p.setAttribute('stroke','#e2453c');p.setAttribute('stroke-width',w/95);p.setAttribute('stroke-linecap','round');p.setAttribute('stroke-linejoin','round');p.id='plan';svg.appendChild(p);
          const len=p.getTotalLength();p.style.strokeDasharray=len;p.style.strokeDashoffset=len;window.__PL=len;
          const g=document.createElementNS(ns,'g');g.id='pin';const [bx,by]=pts[3];g.setAttribute('transform',`translate(${bx},${by})`);
          g.innerHTML=`<circle r="${w/40}" fill="#ffc93a" stroke="#fff" stroke-width="${w/250}"/><circle id="ring" r="${w/40}" fill="none" stroke="#ffc93a" stroke-width="${w/200}"/>`;svg.appendChild(g);
          const nm=['Paříž','Lyon','Marseille','Barcelona'],dx=[1,1,1,1];
          pts.forEach((q,i)=>{if(i<3){const c=document.createElementNS(ns,'circle');c.setAttribute('cx',q[0]);c.setAttribute('cy',q[1]);c.setAttribute('r',w/75);c.setAttribute('fill','#fff');c.setAttribute('stroke','#e2453c');c.setAttribute('stroke-width',w/220);svg.appendChild(c)}
            const tx=document.createElementNS(ns,'text');tx.setAttribute('x',q[0]+w/28);tx.setAttribute('y',q[1]+w/90);tx.setAttribute('class','mlab');tx.setAttribute('font-size',w/(i==3?16:20));tx.setAttribute('font-weight','900');
            tx.setAttribute('font-family','IS,sans-serif');tx.setAttribute('fill','#1e2a33');tx.setAttribute('stroke','#fff');tx.setAttribute('stroke-width',w/180);tx.setAttribute('paint-order','stroke');tx.textContent=nm[i];svg.appendChild(tx)})}""")
        if name == "y5_map":
            await pg.evaluate("h=>{document.getElementById('xtra').innerHTML=h}", '<div class="kmcard"><div id="k0">🚂 Paříž → Barcelona</div><div id="k1">📏 <b>1 259 km</b></div></div>')
            js = ease + film12.pop(["k0", "k1"], [.25, 1.25]) + \
                "{const p=document.getElementById('plan');p.style.strokeDashoffset=__PL*(1-Math.min(1,Math.max(0,(t-.2)/2.4)));const r=document.getElementById('ring');const k=(t%1.2)/1.2;r.setAttribute('r',__V0[2]/40*(1+k*1.6));r.style.opacity=1-k}"
            await pg.evaluate(fx(js))
            await pg.evaluate(ov('<div class="eb">Paříž → Lyon → Marseille</div><div class="ttl">Do Barcelony<br><y>1 259 km</y></div>'))
        else:
            js = ("{const p=document.getElementById('plan');p.style.strokeDashoffset=0;const r=document.getElementById('ring');const k=(t%1.2)/1.2;r.setAttribute('r',__V0[2]/40*(1+k*1.6));r.style.opacity=1-k;"
                  "const [x,y,w]=__V0;const B=__P('barcelona');const u=Math.min(1,t/1.8);const e=u*u*(3-2*u);__vb(x+(B[0]-x)*e*.55,y+(B[1]-y)*e*.55,w*(1-e*.3))}")
            await pg.evaluate(fx(js))
            await pg.evaluate("h=>{document.getElementById('xtra').innerHTML=h}", '<div class="tick"><span>🏖️ Barcelona · <b>moře</b> 🌊</span></div>')
            await pg.evaluate(ov('<div class="eb">Chceš být ve vlaku,</div><div class="ttl">až dorazí<br><y>k moři?</y> 🌊</div>'))
    elif name == "y6_km":      # A každý nový cestující nás posune o kilometr blíž.
        await train(pg, STATE_B)
        await pg.evaluate("()=>{Game.setStop(false);Game.flyTo(%d,.5)}" % N); await steps(pg, 240)
        await setfull(pg, "".join(f'<div class="plus" id="p{i}" style="top:{760 + (i % 2) * 120}px">+1 km 🎫</div>' for i in range(4))
                      + '<div class="tick"><span>🎫 1 cestující = <b>+1 km</b></span></div>')
        adds = [.55, 1.35, 2.15, 2.95]
        js = "".join("{const k=t-%f,e=document.getElementById('p%d');e.style.opacity=k<0?0:Math.max(0,1-k/1.0);e.style.transform=`translateY(${-k*160}px) scale(${k<.15?k/.15:1})`}" % (a, i) for i, a in enumerate(adds))
        js += "{const n=%d+[%s].filter(a=>t>=a).length;if(window.__n24!==n){window.__n24=n;Game.setN(n);Game.flyTo(n,.5)}}" % (N, ",".join(str(a) for a in adds))
        await pg.evaluate(fx(js))
        await pg.evaluate(ov('<div class="eb">Každý nový cestující</div><div class="ttl">nás posune<br><y>o 1 km blíž!</y></div>'))
    elif name == "y8_end":     # Dej follow a nastup, odkaz na web je v biu!
        await train(pg, STATE_B)
        await pg.evaluate("()=>{Game.setStop(false);Game.flyTo(0,.6);Game.setShift(-.13)}"); await steps(pg, 220)
        await pg.evaluate(ov('<div class="eb">@vlak.followeru</div><div class="ttl">Dej follow<br><y>a nastup!</y></div>'))
        await setfull(pg, '<canvas id="fw" width="1080" height="1920"></canvas><div style="position:absolute;left:0;right:0;top:1330px;text-align:center"><span id="fb" style="display:inline-block;background:#2f6f9f;color:#fff;border-radius:22px;padding:24px 56px;font:800 66px/1 IS,sans-serif;box-shadow:0 12px 30px rgba(0,0,0,.25);transform:scale(0)">➕ Sledovat</span>'
                      '<div id="ht" style="margin-top:46px;font:900 70px BS,sans-serif;color:#fff;text-shadow:0 6px 0 rgba(20,40,60,.35);opacity:0">@vlak.followeru 🚂</div></div>')
        js = ease + pop("fb", .2) + "{document.getElementById('ht').style.opacity=t<1.0?0:Math.min(1,(t-1.0)/.3)}" + fireworks([[.6, 300, 480, 45], [1.3, 800, 400, 0], [2.0, 540, 330, 50]])
        await pg.evaluate(fx(js))
        cues = {T(1.58): ov('<div class="eb">Odkaz na web</div><div class="ttl">Je v <y>biu!</y> 👆</div>')}
    await film.record(pg, name, L, cues=cues)
    await ctx.close()

ALL = list(LEN)

async def main():
    names = sys.argv[1:] or ALL
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome",
                                    args=["--no-sandbox", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
        for n in names:
            await shot(n, b)
        await b.close()

if __name__ == "__main__":
    asyncio.run(main())

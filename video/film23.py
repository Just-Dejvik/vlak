# Díl 23: JSME V PAŘÍŽI! – ohňostroj, pařížský vagón pro @jancis, díky všem, hlasování LONDÝN / BARCELONA / ŘÍM.
import asyncio, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film, film2, film3, film4, film5, film6, film7, film12
from playwright.async_api import async_playwright

ROOT = os.path.dirname(os.path.abspath(__file__))
ov, T, steps, fx, ease = film2.ov, film3.T, film3.steps, film4.fx, film4.ease
setfull = film5.setfull
REAL = json.load(open(os.path.join(ROOT, "data", "roster_real.json")))
N = max(e[0] for e in REAL)
PW = 2024
ROUTE = film12.ROUTE
LEN = json.load(open(os.path.join(ROOT, "data", "len23.json"))) if os.path.exists(os.path.join(ROOT, "data", "len23.json")) else {}
STATE = ("()=>{ONLINE=true;S.kmPerPassenger=1;S.followers=%d;S.peak=%d;S.bonusKm=100;S.route=%s;S.vote={at:'pariz',deadline:'',options:[]};S.supporters=%s;renderHud()}"
         % (N, N, json.dumps(ROUTE), json.dumps(film12.SUP)))
MAP = (film7.MAP7.replace('__N__', str(N)).replace('__P__', str(N)).replace('__R__', json.dumps(ROUTE))
       .replace("S.vote={at:'berlin',deadline:'',options:[]}", "S.vote={at:'pariz',deadline:'',options:[]};S.bonusKm=100"))

EXTRA = r"""
#fw{position:absolute;left:0;top:0;width:1080px;height:1920px}
.big{position:absolute;left:0;right:0;text-align:center;font:900 190px/.95 BS,sans-serif;color:#ffd23f;-webkit-text-stroke:14px #13324a;paint-order:stroke fill;transform:scale(0)}
.cf{position:fixed;top:-40px;width:22px;height:34px;z-index:69;border-radius:4px}
.dest{position:absolute;left:70px;right:70px;display:flex;align-items:center;gap:26px;background:#fff;border-radius:36px;padding:24px 34px;box-shadow:0 16px 36px rgba(0,0,0,.3);transform:translateX(1300px)}
.dest .fl{font-size:96px;line-height:1}
.dest .nm{flex:1;font:900 92px/1 BS,sans-serif;color:#1e2a33;text-transform:uppercase}
.dest .nm small{display:block;font:700 40px IS,sans-serif;color:#7b8a97;text-transform:none;margin-top:6px}
.dest .km{font:800 54px IS,sans-serif;color:#2f6f9f;white-space:nowrap}
.winc{position:absolute;left:0;right:0;top:1180px;text-align:center}
.winc span{display:inline-block;background:linear-gradient(#ffe27a,#f0b323);color:#3a2600;border-radius:40px;padding:26px 56px;font:900 120px/1 BS,sans-serif;box-shadow:0 0 60px rgba(255,200,40,.85),0 14px 0 rgba(0,0,0,.2);transform:scale(0)}
"""
DESTS = [("🇬🇧", "Londýn", "tunelem pod mořem", "557 km"), ("🇪🇸", "Barcelona", "slunce a moře", "1 259 km"), ("🇮🇹", "Řím", "nejdelší cesta", "1 544 km")]

def fireworks(shots):
    """2D ohňostroj na plátně #fw. shots = [(t0, x, y, barva)]; vše spočítané z času, bez stavu."""
    return (r"""{const c=document.getElementById('fw');if(c){const g=c.getContext('2d');g.clearRect(0,0,1080,1920);g.globalCompositeOperation='source-over';const S=%s;
for(let k=0;k<S.length;k++){const [t0,x,y,col]=S[k];const up=t-t0;if(up<0)continue;
 if(up<.55){const u=up/.55;const yy=1500-(1500-y)*(1-(1-u)*(1-u));g.fillStyle='rgba(255,140,40,.95)';g.beginPath();g.arc(x,yy,9,0,7);g.fill();continue}
 const k2=up-.55;if(k2>2.2)continue;const a=Math.max(0,1-k2/2.2);
 for(let i=0;i<64;i++){const ang=i/64*6.283+k,sp=330+((i*37)%%7)*30;
   for(let tr=0;tr<4;tr++){const kk=Math.max(0,k2-tr*.05);const px=x+Math.cos(ang)*sp*(1-Math.exp(-kk*2.2))/1.0,py=y+Math.sin(ang)*sp*(1-Math.exp(-kk*2.2))/1.0+90*kk*kk;
     g.fillStyle=`hsla(${col},95%%,${52+tr*8}%%,${a*(1-tr*.2)})`;g.beginPath();g.arc(px,py,9-tr*1.6,0,7);g.fill()}}
 if(k2<.12){const r=g.createRadialGradient(x,y,0,x,y,260);r.addColorStop(0,`hsla(${col},100%%,85%%,.6)`);r.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=r;g.fillRect(x-260,y-260,520,520)}}
 g.globalCompositeOperation='source-over'}}""" % json.dumps(shots))

def confetti(t0, n=90, seed=3):
    import random
    r = random.Random(seed)
    cols = ["#1f4fa8", "#f4f4f0", "#d4303a", "#ffc93a", "#3f8a5c", "#e24a7a"]
    html = "".join(f'<div class="cf" id="cf{i}" style="left:{r.randint(0,1060)}px;background:{r.choice(cols)}"></div>' for i in range(n))
    par = [(r.uniform(0, .7), r.uniform(700, 1300), r.uniform(-120, 120), r.uniform(3, 9)) for _ in range(n)]
    js = (f"{{const P={json.dumps(par)};for(let i=0;i<P.length;i++){{const e=document.getElementById('cf'+i);if(!e)continue;const k=t-{t0}-P[i][0];"
          "if(k<0){e.style.opacity=0;continue}e.style.opacity=1;e.style.transform=`translate(${P[i][2]*k}px,${k*P[i][1]}px) rotate(${k*P[i][3]*80}deg) rotateY(${k*P[i][3]*120}deg)`}}")
    return html, js

def pop(el, t0, wob=True):
    return "{const q=t-%f,e=document.getElementById('%s');if(e)e.style.transform=`scale(${q<0?0:(q<.3?B(q/.3):1+%s*Math.sin(q*5))})`}" % (t0, el, ".03" if wob else "0")

async def mk(b):
    ctx, pg = await film6.mk(b)
    await pg.add_style_tag(content=film12.EXTRA + EXTRA + "#coalPill{display:none!important}")
    await pg.evaluate(STATE)
    return ctx, pg

async def train(pg):
    await pg.evaluate("()=>{const f=document.getElementById('full');f.style.display='none';f.innerHTML=''}")
    await pg.evaluate(film2.TRAIN % (N, json.dumps(REAL), "null"))
    await pg.evaluate(STATE)
    await pg.evaluate(film3.NODRV)

def L(n, d):
    return LEN.get(n, d)

async def shot(name, b):
    ctx, pg = await mk(b)
    if name == "z1_arrive":     # JSME V PAŘÍŽI!
        await train(pg)
        await pg.evaluate("()=>{Game.setStop(true,'pariz','Paříž');Game.flyTo(0,.75);Game.setShift(-.13)}"); await steps(pg, 220)
        h, cj = confetti(.6)
        await setfull(pg, '<canvas id="fw" width="1080" height="1920"></canvas><div class="big" id="bg" style="top:300px">Jsme<br>v Paříži!</div>' + h)
        js = ease + fireworks([[0.0, 300, 520, 45], [.35, 800, 420, 200], [.8, 540, 300, 330], [1.3, 260, 380, 120], [1.6, 840, 560, 0]]) + pop("bg", .45) + cj
        await pg.evaluate(fx(js))
        await film.record(pg, name, L(name, 2.2), cues={0: "()=>{Game.flyTo(0,.55)}"})
    elif name == "z2_map":      # Po více než dvou tisících km jsme dorazili do cíle!
        await pg.evaluate(MAP)
        await pg.evaluate("()=>{const [x,y,w]=__fit(['praha','pariz'],1.25);__vb(x,y,w)}")
        await pg.evaluate(ov('<div class="eb">Z Prahy až do Paříže</div><div class="ttl">Přes<br><y>2 000 km!</y> 🚂</div>'))
        await pg.evaluate("h=>{document.getElementById('xtra').innerHTML=h}", '<div class="kmcard"><div id="k0">🚂 Praha → Paříž</div><div id="k1">✅ 2 124 km</div></div>')
        await pg.evaluate(fx(ease + film12.pop(["k0", "k1"], [.3, 1.4])))
        await film.record(pg, name, L(name, 3.6))
    elif name == "z3_jancis":   # A pařížský vagón s Eiffelovkou získal… Jancis! Gratulujeme!
        await train(pg)
        await pg.evaluate(f"()=>{{Game.flyTo({PW},.6)}}"); await steps(pg, 240)
        await pg.evaluate(film12.cam_js(PW), [9, 5.5, 12, 0, 4, 0]); await steps(pg, 5)
        rev = L("z3_reveal", 2.6)
        await pg.evaluate(ov('<div class="eb">Pařížský vagón 🗼</div><div class="ttl">Získal…<br><y>???</y></div>'))
        h, cj = confetti(rev, seed=8)
        await setfull(pg, '<canvas id="fw" width="1080" height="1920"></canvas><div class="winc"><span id="wn">🏆 @jancis</span></div>' + h)
        js = ease + "{const k=t;window.__cam=[9-k*1.1,5.5-k*.2,12-k*1.4,0,4,0]}" + pop("wn", rev) + cj + \
             fireworks([[rev - .55, 280, 420, 45], [rev - .2, 820, 360, 210], [rev + .3, 540, 260, 0], [rev + .8, 300, 520, 300]])
        await pg.evaluate(fx(js))
        await film.record(pg, name, L(name, 4.6), cues={T(rev): ov('<div class="eb">Gratulujeme! 🎉</div><div class="ttl huge"><y>@jancis</y></div>')})
    elif name == "z4_thanks":   # Děkujeme všem, bez vás by vlak nikdy nedojel.
        await train(pg)
        await pg.evaluate("()=>{Game.setOverview(true,true)}"); await steps(pg, 90)
        await pg.evaluate(ov('<div class="eb">Díky všem</div><div class="ttl"><y>%s</y><br>cestujícím! ❤️</div>' % f"{N:,}".replace(",", " ")))
        await film.record(pg, name, L(name, 3.2))
    elif name == "z5_next":     # Ale cesta nekončí! Kam pojedeme dál?
        await train(pg)
        await pg.evaluate("()=>{Game.setStop(true,'pariz','Paříž');Game.flyTo(0,.9);Game.setShift(.1)}"); await steps(pg, 220)
        await setfull(pg, '<div class="big" id="kd" style="top:760px">Kam<br>dál? 🤔</div>')
        await pg.evaluate(fx(ease + pop("kd", L("z5_pop", 1.3))))
        await pg.evaluate(ov('<div class="eb">Ale…</div><div class="ttl">Cesta<br><y>nekončí!</y></div>'))
        await film.record(pg, name, L(name, 2.8), cues={0: "()=>{Game.flyTo(0,.6)}"})
    elif name in ("z6_dest", "z7_vote"):   # Do Londýna…, do Barcelony, nebo do Říma? / Napište do komentářů…
        await pg.evaluate(MAP)
        await pg.evaluate("()=>{const [x,y,w]=__fit(['pariz','londyn','barcelona','rim'],1.15);__vb(x,y,w)}")
        cards = "".join(f'<div class="dest" id="d{i}" style="top:{760 + i * 250}px"><span class="fl">{f}</span><span class="nm">{n}<small>{s}</small></span><span class="km">{k}</span></div>' for i, (f, n, s, k) in enumerate(DESTS))
        await setfull(pg, '<div style="position:absolute;inset:0;background:rgba(240,246,250,.35)"></div>' + cards)
        times = LEN.get("z6_cards", [.2, 1.6, 2.7]) if name == "z6_dest" else [-1, -1, -1]
        js = ease + "".join("{const k=t-(%f),e=document.getElementById('d%d');e.style.transform=`translateX(${k<0?1300:(k<.35?1300*(1-E(k/.35)):0)}px) scale(${%s})`}" % (tt, i, "1" if name == "z6_dest" else "1+.04*Math.max(0,1-Math.abs(t-%f)*4)" % LEN.get("z7_hl", [.3, 1.2, 2.0])[i]) for i, tt in enumerate(times))
        await pg.evaluate(fx(js))
        if name == "z6_dest":
            await pg.evaluate(ov('<div class="eb">Kam pojedeme?</div><div class="ttl">Vyber<br><y>další cíl!</y></div>'))
        else:
            await pg.evaluate(ov('<div class="eb">Hlasuj v komentářích 💬</div><div class="ttl">Londýn, Barcelona,<br>nebo <y>Řím?</y></div>'))
        await film.record(pg, name, L(name, 3.6))
    elif name == "z8_end":      # Dej follow a nastup, odkaz je v biu!
        await train(pg)
        await pg.evaluate("()=>{Game.setStop(true,'pariz','Paříž');Game.flyTo(0,.6);Game.setShift(-.13)}"); await steps(pg, 220)
        await pg.evaluate(ov('<div class="eb">@vlak.followeru</div><div class="ttl">Dej follow<br><y>a nastup!</y></div>'))
        await setfull(pg, '<canvas id="fw" width="1080" height="1920"></canvas><div style="position:absolute;left:0;right:0;top:1330px;text-align:center"><span id="fb" style="display:inline-block;background:#2f6f9f;color:#fff;border-radius:22px;padding:24px 56px;font:800 66px/1 IS,sans-serif;box-shadow:0 12px 30px rgba(0,0,0,.25);transform:scale(0)">➕ Sledovat</span>'
                      '<div id="ht" style="margin-top:46px;font:900 70px BS,sans-serif;color:#fff;text-shadow:0 6px 0 rgba(20,40,60,.35);opacity:0">@vlak.followeru 🚂</div></div>')
        js = ease + pop("fb", .2) + "{document.getElementById('ht').style.opacity=t<1.0?0:Math.min(1,(t-1.0)/.3)}" + fireworks([[.6, 300, 480, 45], [1.3, 800, 400, 200], [2.0, 540, 330, 0]])
        await pg.evaluate(fx(js))
        await film.record(pg, name, L(name, 3.8), cues={T(L("z8_bio", 1.2)): ov('<div class="eb">Odkaz na web</div><div class="ttl">Je v <y>biu!</y> 👆</div>')})
    await ctx.close()

ALL = ["z1_arrive", "z2_map", "z3_jancis", "z4_thanks", "z5_next", "z6_dest", "z7_vote", "z8_end"]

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

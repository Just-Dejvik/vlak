# Díl 32: Je nás 3 000! Diamantový vagon pro pasažéra 3 000 (s1pankk), kterého nemůžeme najít, a herna za lokomotivou.
# Začátky vět: 0, 2.39, 4.80, 6.56, 9.51, 12.23, 15.10, 17.11, 21.59, 24.26, 26.51, 27.49, 30.46 | konec ≈ 32.31. Bez emoji.
import asyncio, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film, film2, film3, film4, film5, film23, film24, film30
from playwright.async_api import async_playwright

ROOT = os.path.dirname(os.path.abspath(__file__))
ov, T, steps, fx, ease = film2.ov, film3.T, film3.steps, film4.fx, film4.ease
setfull, pop, fireworks = film5.setfull, film23.pop, film23.fireworks
REAL = json.load(open(os.path.join(ROOT, "data", "roster32.json")))
LIVE = json.load(open(os.path.join(ROOT, "data", "state32.json")))
N = 3051
film30.REAL = REAL
film30.N = N
film30.LIVE = dict(film30.LIVE, heroes=LIVE["heroes"], supporters=LIVE["supporters"])
film30.STATE = film24.ST % (N, N, json.dumps(film24.ROUTE2), "barcelona", json.dumps(LIVE["supporters"]))

LEN = {"c1_hook": 4.8, "c2_3000": 4.75, "c3_search": 5.6, "c4_build": 2.05, "c5_feat": 4.5, "c6_herna": 5.95, "c7_cta": 6.6}
ORDER = list(LEN)
LX = -6.9          # společenský vagon (herna) – hned za lokomotivou
EXTRA = r"""
.lounge-chip{display:none!important}
#ov .nk{text-transform:none}
.big32{position:absolute;left:0;right:0;text-align:center;color:#fff;font:900 300px/1 BS,sans-serif;letter-spacing:.01em;text-shadow:0 10px 0 rgba(0,0,0,.18),0 20px 50px rgba(0,0,0,.35)}
.sub32{position:absolute;left:0;right:0;text-align:center;font:700 54px/1 PM,monospace;letter-spacing:.2em;text-transform:uppercase;color:#ffd23f;text-shadow:0 4px 18px rgba(0,0,0,.5)}
.srch32{position:absolute;left:90px;right:90px;top:570px;background:#fff;border-radius:42px;box-shadow:0 22px 60px rgba(10,20,40,.38);padding:34px 36px;transform:scale(0)}
.srch32 .in{display:flex;align-items:center;gap:24px;background:#eef2f6;border-radius:999px;padding:22px 30px;font:700 58px/1 IS,sans-serif;color:#1e2a33}
.srch32 .cur{display:inline-block;width:5px;height:58px;background:#2f6f9f;margin-left:4px;vertical-align:middle}
.srch32 .res{margin-top:26px;display:flex;align-items:center;gap:22px;font:800 50px/1.1 IS,sans-serif;color:#b8231d;opacity:0}
.srch32 .res i{flex:none;width:74px;height:74px;border-radius:50%;background:#b8231d;color:#fff;display:grid;place-items:center;font:900 52px/1 BS,sans-serif;font-style:normal}
.tag32{position:absolute;left:0;right:0;text-align:center}
.tag32 span{display:inline-block;background:#0c1a44;color:#ffdf7a;border:5px solid #ffcf4a;border-radius:999px;padding:20px 50px;font:900 86px/1 BS,sans-serif;letter-spacing:.02em;box-shadow:0 16px 40px rgba(0,0,0,.4);transform:scale(0)}
.tag32 span.w{background:#ffd23f;color:#13324a;border-color:#fff}
"""
# kamera: window.__cp=[px,py,pz,lx,ly,lz]; PATH interpoluje klíčové pozice (t, px,py,pz,lx,ly,lz) se smoothstepem
CAM = ("()=>{window.__cp=null;window.__camOv=(cam)=>{const c=window.__cp;if(!c)return;cam.position.set(c[0],c[1],c[2]);cam.lookAt(c[3],c[4],c[5])};"
       "window.PATH=(K,t)=>{if(t<=K[0][0])return K[0].slice(1);for(let i=1;i<K.length;i++)if(t<=K[i][0]){const a=K[i-1],b=K[i];let u=(t-a[0])/(b[0]-a[0]);u=u*u*(3-2*u);return a.slice(1).map((v,j)=>v+(b[j+1]-v)*u)}return K[K.length-1].slice(1)};"
       "window.SL=()=>__G.slots.find(s=>s.n===3000);}")

def path(keys, off="X"):
    """keys: (t, px,py,pz, lx,ly,lz) s x relativně k proměnné off (X = vagon 3000)"""
    rows = ",".join("[%s,%s+%s,%s,%s,%s+%s,%s,%s]" % (k[0], off, k[1], k[2], k[3], off, k[4], k[5], k[6]) for k in keys)
    return "[" + rows + "]"

async def page(b, n=3000, z=.9):
    ctx, pg = await film30.site_mk(b, n=N, alpine=True)
    await pg.add_style_tag(content=EXTRA)
    await pg.evaluate(f"()=>Game.jump({n},{z})"); await steps(pg, 200)
    await pg.evaluate(CAM)
    return ctx, pg

async def shot(name, b):
    L = LEN[name]; cues = {}
    if name == "c1_hook":       # Postavili jsme diamantovej vagon… pro kluka, kterýho nemůžeme najít.
        ctx, pg = await page(b)
        K = path([(0, .3, 7.3, 3.2, 0, 6.95, 0), (1.3, .9, 7.0, 5.0, 0, 6.6, 0), (3.2, 3.0, 3.9, 14.5, 0, 4.4, 0), (4.8, 3.7, 3.7, 16.5, -.3, 4.3, 0)])
        await pg.evaluate(fx(ease + "const X=SL().g.position.x;window.__cp=PATH(%s,t);" % K))
        await pg.evaluate(ov('<div class="eb">Postavili jsme</div><div class="ttl">diamantový<br><y>vagon</y></div>'))
        cues = {T(2.39): ov('<div class="eb">pro kluka, kterého</div><div class="ttl">nemůžeme<br><y>najít</y></div>')}
    elif name == "c2_3000":     # Je nás tři tisíce! A pasažér číslo tři tisíce je Sipank.
        ctx, pg = await page(b)
        await setfull(pg, '<canvas id="fw" width="1080" height="1920"></canvas><div id="dim" style="position:absolute;inset:0;background:rgba(12,26,68,.45)"></div>'
                          '<div class="sub32" id="s0" style="top:640px">Je nás</div><div class="big32" id="n0" style="top:720px">0</div>'
                          "")
        K1 = path([(0, -30, 22, 34, -8, 2, 0), (1.76, -22, 18, 30, -6, 2, 0)])
        K2 = path([(0, -2.6, 2.9, 9.0, 0, 2.5, 0), (2.95, -1.2, 2.7, 7.4, 0, 2.4, 0)])
        js = ("const X=SL().g.position.x;const a=t<1.76;window.__cp=a?PATH(%s,t):PATH(%s,t-1.76);"
              "const n=Math.round(2950+50*E(Math.min(1,t/.9)));const ne=document.getElementById('n0');ne.textContent=(n>=1000?Math.floor(n/1000)+' '+String(n%%1000).padStart(3,'0'):n);"
              "ne.style.transform=`scale(${t<.9?.9+t*.1:(t<1.05?1+.12*Math.sin((t-.9)/.15*Math.PI):1)})`;"
              "for(const id of ['n0','s0','dim'])document.getElementById(id).style.opacity=a?1:0;"
              "document.getElementById('fw').style.opacity=a?1:0;") % (K1, K2)
        await pg.evaluate(fx(ease + js + fireworks([[.75, 280, 520, 45], [1.0, 800, 440, 45], [1.25, 540, 330, 45]])))
        await pg.evaluate(ov(''))
        cues = {T(1.76): ov('<div class="eb">Pasažér číslo 3 000</div><div class="ttl">je<br><y class="nk">@s1pankk</y></div>')}
    elif name == "c3_search":   # Chtěli jsme se ho zeptat, co chce mít ve vagonu. Jenže jako by se po něm slehla zem.
        ctx, pg = await page(b, n=2990, z=.95)
        await setfull(pg, '<div class="srch32" id="sc"><div class="in"><svg width="58" height="58" viewBox="0 0 24 24" fill="none" stroke="#2f6f9f" stroke-width="2.6" stroke-linecap="round"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5 21 21"/></svg><span id="ty"></span><span class="cur" id="cu"></span></div>'
                          '<div class="res" id="rs"><i>?</i><span>Nikde ho nemůžeme<br>najít</span></div></div>')
        K = path([(0, 5, 6.5, 16, -8, 3.2, 0), (5.6, -30, 6.5, 16, -43, 3.2, 0)])
        js = ("const X=SL()?SL().g.position.x:0;window.__cp=PATH(%s,t);"
              "const nk='@s1pankk';const k=Math.max(0,Math.min(nk.length,Math.floor((t-.55)/.09)));document.getElementById('ty').textContent=nk.slice(0,k);"
              "document.getElementById('cu').style.opacity=(Math.floor(t*2.5)%%2)?0:1;"
              "const r=t-2.72;const rs=document.getElementById('rs');rs.style.opacity=r<0?0:Math.min(1,r/.2);rs.style.transform=`translateX(${r<0?0:Math.sin(r*40)*Math.exp(-r*6)*16}px)`;") % K
        await pg.evaluate(fx(ease + js + pop("sc", .1, False)))
        await pg.evaluate("()=>{window.SL=()=>__G.slots.find(s=>s.n===2990)}")
        await pg.evaluate(ov('<div class="eb">Chtěli jsme se ho zeptat</div><div class="ttl">co chce<br><y>ve vagonu</y></div>'))
        cues = {T(2.72): ov('<div class="eb">Jenže</div><div class="ttl">po něm se<br><y>slehla zem</y></div>')}
    elif name == "c4_build":    # Tak jsme to vzali do vlastních rukou.
        ctx, pg = await page(b)
        # diamant spadne z nebe na podstavec: vložíme ho do pomocné skupiny, kterou posouváme
        await pg.evaluate("()=>{const s=SL();const d=s.diaGem;const g=new THREE.Group();s.dia.add(g);g.add(d);window.__DG=g}")
        K = path([(0, 2.5, 3.4, 12.5, 0, 6.3, 0), (2.05, 1.6, 3.2, 11.0, 0, 6.5, 0)])
        js = ("const X=SL().g.position.x;window.__cp=PATH(%s,t);const q=t-.25;const y=q<0?16:(q<.55?16*(1-(q/.55)*(q/.55)):Math.abs(Math.sin((q-.55)*9))*Math.exp(-(q-.55)*6)*.7);__DG.position.y=y;") % K
        await pg.evaluate(fx(ease + js))
        await pg.evaluate(ov('<div class="eb">Tak jsme to vzali</div><div class="ttl">do vlastních<br><y>rukou</y></div>'))
    elif name == "c5_feat":     # Diamant na střeše, červenej koberec, lustr a zlatej pohár.
        ctx, pg = await page(b, z=.3)
        sw = [0, 1.32, 2.48, 3.15]
        KD = path([(0, 3.0, 7.0, 4.6, 0, 7.15, 0), (1.32, -2.6, 6.9, 4.5, 0, 7.15, 0)])
        KC = path([(0, .4, 3.4, 10.0, 0, .7, 3.2), (1.16, 0, 2.8, 8.6, 0, 1.3, 2.4)])
        KL = path([(0, .9, 2.35, 1.3, -.2, 3.55, -.2), (.67, .5, 2.35, 1.3, -.2, 3.6, -.2)])
        KP = path([(0, .25, 2.55, 1.35, 1.05, 2.2, .45), (1.4, .45, 2.45, 1.25, 1.05, 2.22, .45)])
        js = ("const X=SL().g.position.x;const sw=[%s];let k=0;sw.forEach((s,i)=>{if(t>=s)k=i});const q=t-sw[k];"
              "window.__cp=[PATH(%s,q),PATH(%s,q),PATH(%s,q),PATH(%s,q)][k];SL().front.visible=k<2;") % (",".join(map(str, sw)), KD, KC, KL, KP)
        await pg.evaluate(fx(ease + js))
        await pg.evaluate(ov('<div class="eb">Na střeše</div><div class="ttl"><y>diamant</y></div>'))
        cues = {T(1.32): ov('<div class="eb">Před vagonem</div><div class="ttl">červený<br><y>koberec</y></div>'),
                T(2.48): ov('<div class="eb">Uvnitř</div><div class="ttl"><y>lustr</y></div>'),
                T(3.15): ov('<div class="eb">a k tomu</div><div class="ttl">zlatý<br><y>pohár</y></div>')}
    elif name == "c6_herna":    # A hned za lokomotivou jsme otevřeli hernu. Kulečník, fotbálek, šipky. Pro všechny.
        ctx, pg = await page(b, n=0, z=.9)
        await pg.evaluate("()=>Game.flyTo(-1,.3)"); await steps(pg, 260)
        sw = [0, 2.67, 3.41, 4.19, 4.92]
        KE = path([(0, 13.5, 6.5, 17, 9.5, 3.4, 0), (2.67, 1.2, 4.6, 13, 0, 3.6, 0)], off=str(LX))
        KP = path([(0, -3.6, 3.2, 1.25, -1.9, 2.3, -.1), (.74, -3.1, 3.0, 1.2, -1.7, 2.3, -.1)], off=str(LX))
        KF = path([(0, 3.4, 3.1, 1.2, 2.1, 2.3, 0), (.78, 3.0, 2.9, 1.15, 2.0, 2.3, 0)], off=str(LX))
        KS = path([(0, 4.3, 3.0, .75, 4.65, 2.95, -1.36), (.73, 4.6, 2.98, .55, 4.65, 2.95, -1.36)], off=str(LX))
        KW = path([(0, .8, 3.3, 7.6, 0, 3.9, 0), (1.03, .3, 3.2, 7.0, 0, 3.9, 0)], off=str(LX))
        js = ("const sw=[%s];let k=0;sw.forEach((s,i)=>{if(t>=s)k=i});const q=t-sw[k];window.__cp=[PATH(%s,t),PATH(%s,q),PATH(%s,q),PATH(%s,q),PATH(%s,q)][k];") % (",".join(map(str, sw)), KE, KP, KF, KS, KW)
        await pg.evaluate(fx(ease + js))
        await pg.evaluate(ov('<div class="eb">Hned za lokomotivou</div><div class="ttl">jsme otevřeli<br><y>hernu</y></div>'))
        cues = {T(2.67): ov('<div class="eb">Herna</div><div class="ttl"><y>kulečník</y></div>'),
                T(3.41): ov('<div class="eb">Herna</div><div class="ttl"><y>fotbálek</y></div>'),
                T(4.19): ov('<div class="eb">Herna</div><div class="ttl"><y>šipky</y></div>'),
                T(4.92): ov('<div class="eb">Společný vagon</div><div class="ttl">pro<br><y>všechny</y></div>')}
    elif name == "c7_cta":      # Jestli Sipanka znáš, označ ho v komentářích. Ať ví, že na něj vagon čeká.
        ctx, pg = await page(b)
        await setfull(pg, '<canvas id="fw" width="1080" height="1920"></canvas><div class="tag32" style="top:1390px"><span id="t1">@s1pankk</span></div>')
        K = path([(0, -5.5, 3.0, 13.5, 0, 3.6, 0), (6.4, 5.5, 3.6, 14.5, 0, 3.8, 0)])
        await pg.evaluate(fx(ease + "const X=SL().g.position.x;window.__cp=PATH(%s,t);" % K + pop("t1", .25)
                             + fireworks([[3.2, 280, 420, 45], [3.7, 800, 360, 45], [4.3, 540, 300, 45], [5.0, 300, 480, 45]])))
        await pg.evaluate(ov('<div class="eb">Jestli ho znáš</div><div class="ttl">označ<br><y class="nk">@s1pankk</y></div>'))
        cues = {T(2.97): ov('<div class="eb">Ať ví, že na něj</div><div class="ttl">vagon<br><y>čeká</y></div>')}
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

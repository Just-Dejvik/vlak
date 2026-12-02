# Díl 25: Ukazujeme vaše vagóny – 67 (meme intro), 1739, 1779 a Denis s celopérem (967).
import asyncio, base64, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film, film2, film3, film4, film5, film6, film12, film23, film24
from playwright.async_api import async_playwright

ROOT = os.path.dirname(os.path.abspath(__file__))
ov, T, steps, fx, ease = film2.ov, film3.T, film3.steps, film4.fx, film4.ease
setfull = film5.setfull
fireworks, pop = film23.fireworks, film23.pop
REAL = json.load(open(os.path.join(ROOT, "data", "roster25.json")))
N = max(e[0] for e in REAL)
STATE = film24.ST % (N, N, json.dumps(film24.ROUTE2), "barcelona", json.dumps(film12.SUP))
MEME = "data:image/jpeg;base64," + base64.b64encode(open(os.path.join(ROOT, "meme67.jpg"), "rb").read()).decode()

EXTRA = r"""
#fw{position:absolute;left:0;top:0;width:1080px;height:1920px}
.meme{position:absolute;inset:0;background-size:cover;background-position:center;opacity:0}
.ncd{position:absolute;left:0;right:0;top:640px;text-align:center;transform:scale(0)}
.ncd span{display:inline-block;font:900 340px/.9 BS,sans-serif;color:#ffd23f;-webkit-text-stroke:14px #13324a;paint-order:stroke fill;text-shadow:0 18px 0 #13324a}
.ncd small{display:block;font:900 90px/1 BS,sans-serif;color:#fff;-webkit-text-stroke:8px #13324a;paint-order:stroke fill;letter-spacing:.06em;margin-bottom:14px}
.nkc{position:absolute;left:0;right:0;top:1330px;text-align:center;transform:scale(0)}
.nkc span{display:inline-block;background:#fff;border-radius:30px;padding:22px 42px;font:800 62px/1 IS,sans-serif;color:#1e2a33;box-shadow:0 12px 30px rgba(0,0,0,.28)}
.nkc b{color:#cf4630}
.plate{display:none!important}
.big{position:absolute;left:0;right:0;text-align:center;font:900 190px/.95 BS,sans-serif;color:#ffd23f;-webkit-text-stroke:14px #13324a;paint-order:stroke fill;transform:scale(0)}
"""
# začátky vět: 0, 2.48(tak si ho), 4.02(A…), 6.11, 11.13, 13.80, 16.96, 19.89, 22.67, 25.51, 26.85, 28.42, 29.94, 31.47, 33.03 | konec 37.8
LEN = {"v1_intro": 4.2, "v2_67": 7.2, "v3_1739": 5.95, "v4_1779": 5.8, "v5_mtb": 5.85, "v6_end": 9.5}

async def mk(b):
    ctx, pg = await film6.mk(b)
    await pg.add_style_tag(content=film12.EXTRA + EXTRA + "#coalPill{display:none!important}")
    await pg.evaluate("()=>{const f=document.getElementById('full');f.style.display='none';f.innerHTML=''}")
    await pg.evaluate(film2.TRAIN % (N, json.dumps(REAL), "null"))
    await pg.evaluate(STATE)
    await pg.evaluate(film3.NODRV)
    await pg.evaluate("()=>{Game.setStop(false);document.querySelectorAll('.plate').forEach(e=>e.style.setProperty('display','none','important'))}")
    return ctx, pg

def numcard(n, t0=.05):
    return f'<div class="ncd" id="nc"><small>Vagón č.</small><span>{n}</span></div>', \
        ease + "{const q=t-%f,e=document.getElementById('nc');e.style.transform=`scale(${q<0?0:(q<.3?B(q/.3):(q<1.15?1:Math.max(0,1-(q-1.15)/.2)))})`;e.style.opacity=q>1.35?0:1}" % t0

def chipjs(t0):
    return "{const q=t-%f,e=document.getElementById('ch');e.style.transform=`scale(${q<0?0:(q<.3?B(q/.3):1)})`}" % t0

async def wagon_shot(pg, n, nick, extra_chip, line2):
    """Číslo vagónu → kamera vletí dovnitř → nick a popisek."""
    await pg.evaluate("()=>{Game.jump(%d,.75)}" % n); await steps(pg, 200)
    await pg.add_style_tag(content=".lbl{display:none!important}")
    h, js = numcard(f"{n:,}".replace(",", " "))
    await setfull(pg, h + f'<div class="nkc" id="ch"><span>@{nick} {extra_chip}</span></div>')
    await pg.evaluate(fx(js + chipjs(1.5)))
    return {T(.9): "()=>{Game.flyTo(%d,.24)}" % n, T(1.45): ov(line2)}

async def shot(name, b):
    ctx, pg = await mk(b)
    L = LEN[name]; cues = {}
    if name == "v1_intro":     # Chtěli jste vagón 67… [meme + boom] …tak si ho jdeme ukázat!
        await pg.evaluate("()=>{Game.jump(0,.6);Game.setShift(-.1)}"); await steps(pg, 200)
        await setfull(pg, f'<div class="meme" id="mm" style="background-image:url({MEME})"></div>')
        js = ("{const q=t-1.98,e=document.getElementById('mm');e.style.opacity=q<0?0:(q<.06?.5*q/.06:(q<1.05?.5:Math.max(0,.5-(q-1.05)/.25*.5)));"
              "const sh=q>0&&q<.45?(1-q/.45)*26:0;document.body.style.transform=`translate(${Math.sin(t*90)*sh}px,${Math.cos(t*77)*sh}px)`;e.style.transform=`scale(${1.12-Math.min(1,Math.max(0,q)/1.2)*.12})`}")
        await pg.evaluate(fx(js))
        await pg.evaluate(ov('<div class="eb">Chtěli jste…</div><div class="ttl huge"><y>Vagón 67</y></div>'))
        cues = {0: "()=>{Game.flyTo(40,.62)}", T(2.48): ov('<div class="eb">Tak si ho</div><div class="ttl">jdeme<br><y>ukázat! 🔎</y></div>'), T(3.0): "()=>{Game.flyTo(67,.62)}"}
    elif name == "v2_67":      # A… je prázdný! Cestující vystoupil a vagón čeká, až se vrátí.
        await pg.evaluate("()=>{Game.jump(67,.62)}"); await steps(pg, 200)
        await pg.evaluate("()=>{__G.avatarSlot.scale.setScalar(1e-4);__G.petSlot.scale.setScalar(1e-4)}")
        await setfull(pg, '<div class="big" id="pz" style="top:1260px">Prázdný!<br>😱</div>')
        await pg.evaluate(fx(ease + "{const q=t-.85,e=document.getElementById('pz');e.style.transform=`scale(${q<0?0:(q<.3?B(q/.3):(q<1.6?1:Math.max(0,1-(q-1.6)/.25)))}) rotate(-4deg)`}"))
        await pg.evaluate(ov('<div class="eb">Vagón č. 67</div><div class="ttl">A je…<br><y>🥁</y></div>'))
        cues = {T(.25): "()=>{Game.flyTo(67,.24)}", T(.85): ov('<div class="eb">Vagón č. 67</div><div class="ttl huge"><y>…nikdo! 🦗</y></div>'),
                T(2.1): ov('<div class="eb">Cestující vystoupil</div><div class="ttl">Vagón čeká,<br><y>až se vrátí</y> 🪑</div>')}
    elif name == "v3_1739":
        cues = await wagon_shot(pg, 1739, "adamovanatalie02", "🐶", '<div class="eb">Vagón č. 1 739</div><div class="ttl">Natálie<br><y>a pejsek</y> 🐶</div>')
    elif name == "v4_1779":
        cues = await wagon_shot(pg, 1779, "adinka_kadinkaa", "👑", '<div class="eb">Vagón č. 1 779</div><div class="ttl">Adinka<br><y>s korunkou</y> 👑</div>')
    elif name == "v5_mtb":     # Denis si přál horské kolo. Tak tady ho má. Černé celopéro!
        await pg.evaluate("()=>{Game.jump(967,.24)}"); await steps(pg, 220)
        await setfull(pg, '<div class="nkc" id="ch"><span>@denis_.v15 🚵</span></div><div class="big" id="cp" style="top:1180px;font-size:150px">Černé<br>celopéro!</div><canvas id="fw" width="1080" height="1920"></canvas>')
        # kamera: nejdřív celý vagón, u „Tak tady ho má“ najede na kolo
        js = ease + chipjs(.2) + "{if(t>2.7)document.getElementById('ch').style.opacity=Math.max(0,1-(t-2.7)/.25)}" + pop("cp", 4.2) + fireworks([[2.95, 300, 520, 45], [3.3, 800, 470, 0]]) + \
            ("{const k=Math.min(1,Math.max(0,(t-2.75)/.9)),e=k*k*(3-2*k);const W=window.__w967;if(W===undefined){window.__w967=null}"
             "window.__camOv=(c)=>{if(e<=0)return;const p0=c.position.clone(),q=c.getWorldDirection(new THREE.Vector3()).multiplyScalar(6).add(p0);"
             "const bx=window.__bikeX;const tp=new THREE.Vector3(bx-1.0,2.8,2.7),tl=new THREE.Vector3(bx+.15,1.9,-.95);c.position.lerpVectors(p0,tp,e);q.lerp(tl,e);c.lookAt(q)}}")
        await pg.evaluate("()=>{window.__bikeX=__G.interior.position.x-3.0}")
        await pg.evaluate(fx(js))
        await pg.evaluate(ov('<div class="eb">Vagón č. 967</div><div class="ttl">Denis si přál<br><y>horské kolo</y> 🚲</div>'))
        cues = {T(2.75): ov('<div class="eb">Vagón č. 967</div><div class="ttl huge"><y>Tak tady!</y></div>')}
    elif name == "v6_end":     # Chceš taky vlastní vagón? Dej follow… + napiš do komentářů
        await pg.evaluate("()=>{Game.flyTo(0,.6);Game.setShift(-.13)}"); await steps(pg, 220)
        await pg.evaluate(ov('<div class="eb">Chceš taky</div><div class="ttl">vlastní<br><y>vagón?</y> 🚂</div>'))
        await setfull(pg, '<canvas id="fw" width="1080" height="1920"></canvas><div style="position:absolute;left:0;right:0;top:1330px;text-align:center"><span id="fb" style="display:inline-block;background:#2f6f9f;color:#fff;border-radius:22px;padding:24px 56px;font:800 66px/1 IS,sans-serif;box-shadow:0 12px 30px rgba(0,0,0,.25);transform:scale(0)">➕ Sledovat</span>'
                      '<div id="cm" style="margin-top:46px;opacity:0"><span style="display:inline-block;background:#fff;border-radius:26px;padding:20px 36px;font:800 56px/1.15 IS,sans-serif;color:#1e2a33;box-shadow:0 12px 30px rgba(0,0,0,.25)">💬 Napiš číslo vagónu!</span></div></div>')
        js = ease + pop("fb", 1.55) + "{document.getElementById('cm').style.opacity=t<4.6?0:Math.min(1,(t-4.6)/.3)}" + fireworks([[1.7, 300, 480, 45], [2.4, 800, 400, 0], [3.2, 540, 330, 50]])
        await pg.evaluate(fx(js))
        cues = {T(1.52): ov('<div class="eb">@vlak.followeru</div><div class="ttl">Dej follow<br><y>a nastup!</y></div>'),
                T(3.05): ov('<div class="eb">Odkaz na web</div><div class="ttl">Je v <y>biu!</y> 👆</div>'),
                T(4.61): ov('<div class="eb">Který vagón</div><div class="ttl">ukážeme<br><y>příště?</y> 👇</div>')}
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

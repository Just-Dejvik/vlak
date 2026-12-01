# Ukázka nového designu vlaku (jen náhled, ne na web): filmové průlety kolem jedoucího vlaku.
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film, film3, film4, film24
from playwright.async_api import async_playwright
steps, fx = film3.steps, film4.fx
E = "const E=u=>u<0?0:u>1?1:u*u*(3-2*u);const L=(a,b,u)=>a+(b-a)*u;"
# kamera: (od pozice, do pozice, cíl od, cíl do, fov) v souřadnicích lokomotivy (x posunuté o loco.position.x)
SHOTS = {
  "d1_front": (4.0, [30, 1.6, 10], [17, 2.3, 7.2], [11, 2.0, 0], [9, 2.6, 0], 40),
  "d2_wheels": (3.2, [15, 1.7, 8.2], [7, 1.9, 7.8], [12, 1.3, 0], [8, 1.6, 0], 44),
  "d3_cab": (3.0, [8, 4.6, 9], [1, 5.4, 9.5], [6, 3.4, 0], [-1, 3.4, 0], 42),
  "d4_wagons": (4.0, [-4, 3.6, 9.5], [-34, 4.2, 10], [-12, 2.9, 0], [-44, 3.0, 0], 46),
  "d5_gang": (2.6, [-35.2, 2.2, 5.6], [-37.4, 3.4, 6.2], [-39.2, 2.0, 0], [-39.2, 2.6, 0], 44),
  "d6_wide": (4.2, [-10, 6, 28], [22, 14, 50], [-14, 2.5, 0], [-40, 2, 0], 42),
}
async def shot(b, name):
    L_, p0, p1, l0, l1, fov = SHOTS[name]
    ctx, pg = await film24.mk(b)
    await film24.train(pg, film24.STATE_B)
    await pg.evaluate("()=>{Game.setStop(false);Game.flyTo(0,.6)}"); await steps(pg, 200)
    await pg.evaluate("()=>{document.querySelectorAll('.lbl').forEach(e=>e.style.display='none');const st=document.createElement('style');st.textContent='.lbl{display:none!important}';document.head.appendChild(st)}")
    js = E + "{const u=E(t/%f),ox=__LOCO.position.x,p0=%s,p1=%s,l0=%s,l1=%s;window.__camOv=c=>{c.clearViewOffset();c.fov=%f;c.updateProjectionMatrix();c.position.set(ox+L(p0[0],p1[0],u),L(p0[1],p1[1],u),L(p0[2],p1[2],u));c.lookAt(ox+L(l0[0],l1[0],u),L(l0[1],l1[1],u),L(l0[2],l1[2],u))}}" % (L_, p0, p1, l0, l1, fov)
    await pg.evaluate(fx(js))
    await film.record(pg, name, L_)
    await ctx.close()
async def main():
    names = sys.argv[1:] or list(SHOTS)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
        for n in names: await shot(b, n)
        await b.close()
if __name__ == "__main__":
    asyncio.run(main())

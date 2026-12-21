# Díl 36: Santa letos zastaví jenom v jednom městě. Bez nadpisů a karet, jen obraz + vyskakující titulky (assemble36.py).
import asyncio, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film, film2, film3, film30, film32
from playwright.async_api import async_playwright
ROOT = os.path.dirname(os.path.abspath(__file__))
film30.REAL = json.load(open(f"{ROOT}/data/roster32.json"))
CSS = ".lounge-chip,.goal-chip,.stat.snd,.lbl,#labels,#ov,#full{display:none!important}"
#        začátky ve výsledku: 0, 2.80, 4.55, 5.44, 7.22, tabule 8.50 a 11.28, 14.00
LEN = {"santa": 2.80, "pass": 1.75, "deer": .90, "lights": 1.78, "front": 1.27, "b1": 2.78, "b2": 2.72, "stop": 3.75}
async def main():
    names = sys.argv[1:] or list(LEN)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
        ctx, pg = await film30.site_mk(b, n=3112, alpine=True)
        await pg.add_style_tag(content=CSS)
        await pg.evaluate("()=>document.fonts.load('600 80px IS')"); await pg.wait_for_timeout(300)
        await pg.evaluate("(" + open(f"{ROOT}/scene36.js").read().split("\n", 1)[1] + ")()")
        for n in names:
            await pg.evaluate("j=>Game.jump(j,.9)", 3 if n == "lights" else 0)
            await pg.evaluate("n=>SHOT36(n)", n)
            for _ in range(25): await pg.evaluate("__step(33.333)")     # usazení kouře a sněhu
            await pg.evaluate("n=>SHOT36(n)", n)
            await film.record(pg, "r36_" + n, LEN[n])
        await b.close()
asyncio.run(main())

# Díl 37: 26 komentářů = 1 hlas. python3 film37.py [záběr …]
import asyncio, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film, film30
from playwright.async_api import async_playwright
ROOT = os.path.dirname(os.path.abspath(__file__))
film30.REAL = json.load(open(f"{ROOT}/data/roster32.json"))
CSS = ".lounge-chip,.goal-chip,.stat.snd,.lbl,#labels,#ov,#full{display:none!important}"
LEN = {"tr": 3.3, "hlas": 1.8, "vim": 4.12, "lidi": 1.75, "kom": 1.3, "praha": 1.55, "sam": 2.62, "sous": 1.2, "hod": 2.8}
async def main():
    names = sys.argv[1:] or list(LEN)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
        ctx, pg = await film30.site_mk(b, n=3112, alpine=True)
        await pg.add_style_tag(content=CSS)
        await pg.evaluate("()=>Promise.all([document.fonts.load('600 80px IS'),document.fonts.load('700 80px IS')])"); await pg.wait_for_timeout(300)
        for f in ("scene36.js", "scene37.js"): await pg.evaluate("(" + open(f"{ROOT}/{f}").read().split("\n", 1)[1] + ")()")
        for n in names:
            await pg.evaluate("j=>Game.jump(j,.9)", 0)
            await pg.evaluate("n=>SHOT37(n)", n)
            for _ in range(25): await pg.evaluate("__step(33.333)")
            await pg.evaluate("n=>SHOT37(n)", n)
            await film.record(pg, "r37_" + n, LEN[n])
        await b.close()
asyncio.run(main())

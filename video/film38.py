# Díl 38: Praha porazila Brno o dva hlasy. python3 film38.py [záběr …]
import asyncio, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film, film30
from playwright.async_api import async_playwright
ROOT = os.path.dirname(os.path.abspath(__file__))
film30.REAL = json.load(open(f"{ROOT}/data/roster32.json"))
CSS = ".lounge-chip,.goal-chip,.stat.snd,.lbl,#labels,#ov,#full,.ovpins,#ovPins{display:none!important}"
LEN = {"ridi": 2.85, "vagon": 2.3, "tisice": 2.1, "mesta": 1.8, "santa": 1.6, "pretah": 2.5, "david": 2.45, "silvestr": 2.0, "nesmi": 2.0, "napis": 1.45, "hlas": 2.85}
async def main():
    names = sys.argv[1:] or list(LEN)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
        ctx, pg = await film30.site_mk(b, n=3121, alpine=True)
        await pg.add_style_tag(content=CSS)
        await pg.evaluate("()=>Promise.all([document.fonts.load('600 80px IS'),document.fonts.load('700 80px IS')])"); await pg.wait_for_timeout(300)
        for f in ("scene36.js", "scene37.js", "scene38.js"): await pg.evaluate("(" + open(f"{ROOT}/{f}").read().split("\n", 1)[1] + ")()")
        for n in names:
            if n == "tisice":                                   # celý vlak shora (pohled z webu)
                await pg.evaluate("()=>{SHOT38('santa');R36.fn=null;window.__spd=1;Game.setOverview(true,true)}")
                for _ in range(4): await pg.evaluate("__step(33.333)")
                await pg.evaluate("()=>OV38()")
                await film.record(pg, "r38_" + n, LEN[n]); await pg.evaluate("()=>Game.setOverview(false,true)"); continue
            await pg.evaluate("j=>Game.jump(j,.9)", 650 if n == "vagon" else 0)
            await pg.evaluate("n=>SHOT38(n)", n)
            for _ in range(25): await pg.evaluate("__step(33.333)")
            await pg.evaluate("n=>SHOT38(n)", n)
            await film.record(pg, "r38_" + n, LEN[n])
        await b.close()
asyncio.run(main())

"""Screenshot: world map (phone + short landscape) and level 1/5 of each world given on the command line."""
import sys, os
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from mp_common import *
OUT = '/tmp/katak-shots/'
os.makedirs(OUT, exist_ok=True)
WS = [int(x) for x in sys.argv[1].split(',')]
srv = Srv(8851)
try:
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome', headless=True, args=['--no-sandbox'])
        for (vw, vh, tag) in [(390, 760, 'phone'), (800, 400, 'land')]:
            ctx = b.new_context(viewport={'width': vw, 'height': vh}); pg = ctx.new_page(); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)))
            ctx.add_init_script("localStorage.setItem('katak-quest','9')")
            pg.goto(srv.url); pg.wait_for_timeout(400)
            pg.click('#mAdv'); pg.wait_for_timeout(300); pg.screenshot(path=f'{OUT}map_{tag}.png')
            for w in WS:
                pg.evaluate(f'document.querySelector("#worldsX").click()'); pg.evaluate('document.querySelector("#mAdv").click()')
                pg.evaluate(f'document.querySelector(".wcard.w{w}").click()'); pg.wait_for_timeout(300)
                for lv in (1, 5):
                    pg.evaluate(f'window.__katak.restart(window.__katak.quest.state().base + {(lv - 1) * 8})')
                    for k in range(2):
                        pg.wait_for_timeout(1300); pg.screenshot(path=f'{OUT}s_{tag}_w{w}_l{lv}_{k}.png')
            print(tag, 'errors:', errs[:3])
            ctx.close()
finally:
    srv.stop()

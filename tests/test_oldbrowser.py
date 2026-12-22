"""Old browser without ctx.roundRect: desert/candy/beach must keep rendering, no errors; tumbleweeds stay off pads."""
import sys; sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from mp_common import *
srv = Srv(8871)
try:
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome', headless=True, args=['--no-sandbox'])
        ctx = b.new_context(viewport={'width': 390, 'height': 760}); pg = ctx.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        ctx.add_init_script("delete CanvasRenderingContext2D.prototype.roundRect; localStorage.setItem('katak-quest','10')")
        pg.goto(srv.url); pg.wait_for_timeout(400)
        chk('roundRect was missing and the game installed its own', pg.evaluate('typeof CanvasRenderingContext2D.prototype.roundRect') == 'function')
        for w in (7, 8, 5):
            pg.evaluate('document.querySelector("#mAdv").click()'); pg.evaluate(f'document.querySelector(".wcard.w{w}").click()')
            pg.evaluate('window.__katak.restart(window.__katak.quest.state().base + 32)')
            t0 = pg.evaluate('window.__katak.info().camX'); pg.wait_for_timeout(600)
            f0 = pg.evaluate('new Promise(r => { let n = 0; const s = performance.now(); const f = () => { if (++n < 30) requestAnimationFrame(f); else r(1000 * n / (performance.now() - s)); }; requestAnimationFrame(f); })')
            chk(f'world {w + 1}: frames keep running without roundRect ({f0:.0f} fps)', f0 > 20)
            if w == 7: pg.screenshot(path='/tmp/katak-shots/oldbrowser_desert.png')
        # tumbleweed never reaches a pad
        bad = 0
        for _ in range(10):
            pg.evaluate('document.querySelector("#homeBtn").click()'); pg.evaluate('document.querySelector(".wcard.w7").click()')
            pg.evaluate('window.__katak.restart(window.__katak.quest.state().base + 32)')
            for _ in range(8):
                ps = pg.evaluate('window.__katak.pads()'); ob = [o for o in pg.evaluate('window.__katak.obs()') if o['k'] == 'tumble']
                for o in ob:
                    for q in ps:
                        if abs(o['x'] - q['x']) < q['r'] + 4 and o['y'] > -40: bad += 1
                pg.wait_for_timeout(250)
        chk(f'tumbleweeds stay in the gaps ({bad} touches)', bad == 0)
        chk('no page errors', errs == []); print(errs[:3])
finally: srv.stop()
summary()

"""Evaluate difficulty: per world a noisy 'kid' bot plays all 5 levels; count jumps and falls per level. Screenshot each level.
usage: eval_play.py <worlds-unlocked> <noise> <w,w,...> [port]"""
import sys, json, time, os
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from mp_common import *
OUT = '/tmp/katak-shots/'
os.makedirs(OUT, exist_ok=True)
NW = int(sys.argv[1]); NOISE = float(sys.argv[2]); WS = [int(x) for x in sys.argv[3].split(',')]
PORT = int(sys.argv[4]) if len(sys.argv) > 4 else 8841
# noisy bot: aim at the next pad centre (accounting for slide/sway as autoJump does) plus a random power error
NOISY = """(n) => { const k = window.__katak; if (!k.autoJump()) return 0; return 1; }"""
srv = Srv(PORT)
try:
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome', headless=True, args=['--no-sandbox'])
        ctx = b.new_context(viewport={'width': 900, 'height': 500}); pg = ctx.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        ctx.add_init_script(f"localStorage.setItem('katak-quest','{NW}')")
        pg.goto(srv.url); pg.wait_for_timeout(500)
        report = {}
        for w in WS:
            pg.evaluate('document.querySelector("#mAdv").click()'); pg.wait_for_timeout(200)
            pg.evaluate(f'document.querySelector(".wcard.w{w}").click()'); pg.wait_for_timeout(400)
            jumps = falls = 0; per = {}; t0 = time.time(); shot = set(); last = 'idle'
            while time.time() - t0 < 240:
                if pg.evaluate('window.__katak.quest.state().done'): break
                i = pg.evaluate('window.__katak.info()')
                lv = ((i['level'] - 1) % 5) + 1
                if lv not in shot and i['state'] == 'idle':
                    pg.wait_for_timeout(900); pg.screenshot(path=f'{OUT}w{w}_l{lv}.png'); shot.add(lv)
                    i = pg.evaluate('window.__katak.info()')
                if i['state'] in ('swim', 'fall') and last not in ('swim', 'fall'):
                    falls += 1; key = f"{lv}{'b' if i['state'] == 'fall' else 'm'}"; per[key] = per.get(key, 0) + 1
                last = i['state']
                if i['state'] == 'idle' and pg.evaluate('(n) => window.__katak.noisyJump(n)', NOISE): jumps += 1
                time.sleep(0.05)
            report[w] = {'done': pg.evaluate('window.__katak.quest.state().done'), 'jumps': jumps, 'falls': falls, 'per_level': per, 'sec': round(time.time() - t0)}
            print('world', w, report[w], flush=True)
        print('pageerrors:', errs[:5])
finally:
    srv.stop()

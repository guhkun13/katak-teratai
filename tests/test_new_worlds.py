"""Mechanics of worlds 6-10: turtles dive, bounce mushrooms, desert wind, jelly pads, low gravity, obstacle sets."""
import sys, time
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from mp_common import *
srv = Srv(8861)
EXPECT = {5: {'gull', 'dolphin'}, 6: {'bee', 'spore'}, 7: {'tumble', 'vulture'}, 8: {'lolli', 'gummy'}, 9: {'ufo', 'comet'}}
try:
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome', headless=True, args=['--no-sandbox'])
        ctx = b.new_context(viewport={'width': 900, 'height': 500}); pg = ctx.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        ctx.add_init_script("localStorage.setItem('katak-quest','10')")
        pg.goto(srv.url); pg.wait_for_timeout(500)
        def world(w, lv):
            pg.evaluate('document.querySelector("#mAdv").click()')
            pg.evaluate(f'document.querySelector(".wcard.w{w}").click()'); pg.wait_for_timeout(200)
            pg.evaluate(f'window.__katak.restart(window.__katak.quest.state().base + {(lv - 1) * 8})'); pg.wait_for_timeout(300)
        # obstacle sets at level 5, over several fresh rivers
        for w, want in EXPECT.items():
            seen = set(); pads = set()
            for _ in range(12):
                world(w, 5); seen |= {o['v'] for o in pg.evaluate('window.__katak.obs()')}; pads |= {x['t'] for x in pg.evaluate('window.__katak.pads()')}
            chk(f'world {w + 1}: level 5 obstacles are {sorted(want)} (seen {sorted(seen)})', seen == want)
            if w == 5: chk('beach: turtles that dive appear', 'dive' in pads)
            if w == 6: chk('mushroom: bounce mushrooms appear', 'bounce' in pads)
            if w == 8: chk('candy: jelly pads appear', 'jelly' in pads)
        # world 1-5 obstacles unchanged
        world(4, 5); chk('volcano still has its own obstacles', {o['v'] for o in pg.evaluate('window.__katak.obs()')} <= {'bat', 'lava', 'meteor'})
        # beach: a turtle goes under and comes back
        for _ in range(20):
            world(5, 4)
            if any(x['t'] == 'dive' for x in pg.evaluate('window.__katak.pads()')): break
        hist = set()
        for _ in range(40):
            hist |= {x['sunk'] for x in pg.evaluate('window.__katak.pads()') if x['t'] == 'dive'}; pg.wait_for_timeout(200)
        chk('beach: diving turtle is sometimes under and sometimes up', hist == {True, False})
        # standing on a turtle when it dives -> swim back to a safe (non-dive) pad
        ok = False
        for _ in range(30):
            world(5, 4)
            r = pg.evaluate("""async () => { const k = window.__katak;
                for (let n = 0; n < 6; n++) { const ps = k.pads(), i = k.info(); const nx = ps.find(p => p.i === i.cur + 1);
                  if (!nx) return 'nonext'; if (nx.t === 'dive') { k.autoJump(); await new Promise(r => setTimeout(r, 1500)); return k.info().cur === nx.i ? 'on' : 'miss'; }
                  k.autoJump(); await new Promise(r => setTimeout(r, 1500)); } return 'none'; }""")
            if r == 'on':
                t0 = time.time(); swam = False
                while time.time() - t0 < 8:
                    i = pg.evaluate('window.__katak.info()')
                    if i['state'] == 'swim': swam = True
                    if swam and i['state'] == 'idle': break
                    pg.wait_for_timeout(100)
                cur = pg.evaluate('(() => { const k = window.__katak, i = k.info(); return k.pads().find(p => p.i === i.cur).t })()')
                ok = swam and cur != 'dive'; break
        chk('beach: frog on a diving turtle swims back to a safe pad', ok)
        # mushroom: landing on a bounce mushroom jumps on by itself
        ok = False
        for _ in range(30):
            world(6, 3)
            r = pg.evaluate("""async () => { const k = window.__katak;
                for (let n = 0; n < 8; n++) { const ps = k.pads(), i = k.info(); const nx = ps.find(p => p.i === i.cur + 1);
                  if (!nx) return -1; k.autoJump(); await new Promise(r => setTimeout(r, 1600));
                  if (nx.t === 'bounce' && k.info().cur === nx.i) { await new Promise(r => setTimeout(r, 2200)); return k.info().cur - nx.i; } } return -2; }""")
            if r != -2: ok = r >= 1; break
        chk('mushroom: bounce mushroom carries the frog to the next pad without input', ok)
        # desert: wind at level 2+, alternating direction, the aim/landing accounts for it
        world(7, 1); w1 = pg.evaluate('window.__katak.wind()')
        world(7, 2); w2 = pg.evaluate('window.__katak.wind()')
        world(7, 3); w3 = pg.evaluate('window.__katak.wind()')
        chk(f'desert: no wind at level 1, wind at 2 and 3 in opposite directions ({w1}, {w2}, {w3})', w1 == 0 and w2 != 0 and w3 != 0 and (w2 > 0) != (w3 > 0))
        world(7, 3); pg.evaluate('window.__katak.autoJump()'); pg.wait_for_timeout(40)
        j = pg.evaluate('window.__katak.jump()'); nx = pg.evaluate('(() => { const k = window.__katak; return k.pads()[1].x })()')
        chk('desert: a jump aimed with the wind lands on the next pad', j and abs(j['x1'] - nx) < 30)
        world(0, 2); chk('no wind outside the desert', pg.evaluate('window.__katak.wind()') == 0)
        # candy: jelly changes size
        for _ in range(20):
            world(8, 3)
            if any(x['t'] == 'jelly' for x in pg.evaluate('window.__katak.pads()')): break
        r1 = [x['r'] for x in pg.evaluate('window.__katak.pads()') if x['t'] == 'jelly']; pg.wait_for_timeout(700)
        r2 = [x['r'] for x in pg.evaluate('window.__katak.pads()') if x['t'] == 'jelly']
        chk('candy: jelly pads grow and shrink', r1 and any(abs(a - b2) > 2 for a, b2 in zip(r1, r2)))
        # space: same jump, longer flight
        world(0, 1); pg.evaluate('window.__katak.autoJump()'); pg.wait_for_timeout(30); d0 = pg.evaluate('window.__katak.jump()')
        world(9, 1); pg.evaluate('window.__katak.autoJump()'); pg.wait_for_timeout(30); d9 = pg.evaluate('window.__katak.jump()')
        chk('space: jumps float longer (low gravity)', d0 and d9 and d9['dur'] / (0.5 + (d9['x1'] - d9['x0']) / 700) > 1.3 and d0['dur'] / (0.5 + (d0['x1'] - d0['x0']) / 700) < 1.01)
        # first lap stays gentle: never an obstacle in the gap next to a sinking/diving pad, never after a bounce
        bad = 0
        for w in (5, 6, 7, 8, 9):
            for _ in range(6):
                world(w, 5)
                ps = sorted(pg.evaluate('window.__katak.pads()'), key=lambda x: x['i']); ob = pg.evaluate('window.__katak.obs()')
                for a, c in zip(ps, ps[1:]):
                    mid = (a['x'] + c['x']) / 2
                    near = [o for o in ob if abs(o['a'] - mid) < 32]
                    if (a['t'] in ('sink', 'dive', 'bounce') or c['t'] in ('sink', 'dive')) and near: bad += 1
        chk(f'gentle first lap: no obstacle next to sinking/diving pads or after a bounce ({bad} found)', bad == 0)
        chk('no page errors', errs == []); print(errs[:3])
        b.close()
finally:
    srv.stop()
summary()

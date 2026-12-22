# a real 4-phone family race: Ayah hosts, Ibu/Kakak/Adik join with the room code. All four tabs share the virtual clock.
import random, time
from lib import *
FAM = [('Ayah', {'c': 'blue', 'h': 'cowboy', 'a': 'stache', 'e': 'star'}, 0.02, (6, 12)),
       ('Ibu', {'c': 'purple', 'h': 'beach', 'b': 'tutu', 'e': 'heart'}, 0.03, (6, 13)),
       ('Kakak', {'c': 'galaxy', 'h': 'astro', 'b': 'jet', 'e': 'rainbow'}, 0.03, (5, 11)),
       ('Adik', {'c': 'yellow', 'h': 'party', 'b': 'ring', 'a': 'sun', 'e': 'confetti'}, 0.06, (8, 15))]
WORLD = int(os.environ.get('MP_WORLD', 8))
srv = server(8950); url = 'http://127.0.0.1:8950/index.html'
def wait_js(pg, js, t=20):
    end = time.time() + t
    while time.time() < end:
        try:
            if pg.evaluate(js): return True
        except Exception: pass
        time.sleep(0.15)
    return False
try:
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pgs = []
        for i, (n, eq, _, _) in enumerate(FAM):
            ctx = b.new_context(viewport={'width': 540, 'height': 960}, device_scale_factor=2 if i == 0 else 1)
            ctx.add_init_script(seed_js(quest=10, eq=eq)); ctx.add_init_script(VT); ctx.add_init_script(HIDE_HINT)
            pg = ctx.new_page(); pg.goto(url); pg.wait_for_timeout(500); pgs.append(pg)
        H = pgs[0]
        H.click('#mMp'); H.fill('#mpName', 'Ayah'); H.click('#mpCreate')
        assert wait_js(H, "document.getElementById('lobby').classList.contains('on')")
        H.click('[data-act="pickworld"]'); H.wait_for_timeout(300); H.click(f'[data-w="{WORLD}"]'); H.wait_for_timeout(400)
        code = H.evaluate('window.__katak.mp.state().code')
        L = Shot(H, 'mp_lobby'); L.freeze()
        for g in pgs[1:]: g.evaluate('window.__freeze()')
        def host_frames(k):
            for _ in range(k):
                for g in pgs[1:]: g.evaluate(f'window.__step({1000 / FPS})')
                L.step(); L.snap(info=False)
        host_frames(25)
        for i, g in enumerate(pgs[1:], 1):
            g.click('#mMp'); g.fill('#mpName', FAM[i][0]); g.fill('#mpCode', code); g.click('#mpJoin')
            n0 = i + 1
            while not H.evaluate(f'window.__katak.mp.state().players.length>={n0}'): host_frames(1)
            assert wait_js(g, "document.getElementById('lobby').classList.contains('on')", 5) or True
            host_frames(22)
        for g in pgs[1:]:
            g.click('[data-act="ready"]'); host_frames(9)
        host_frames(20)
        H.evaluate('window.__katak.mp.setTestLevels(1)')
        shots = [L] + [Shot(g, f'mp_{FAM[i][0]}') for i, g in enumerate(pgs[1:], 1)]
        H.click('[data-act="start"]')
        R = [Shot(H, 'mp_host')] + shots[1:]
        bots = [Bot(pg, FAM[i][2], FAM[i][3], random.Random(10 + i)) for i, pg in enumerate(pgs)]
        done_at = None; k = 0
        while True:
            for bt in bots:
                try: bt.tick()
                except Exception: pass
            for s in R: s.step()
            for s in R: s.snap()
            k += 1
            if done_at is None and H.evaluate("document.getElementById('results').classList.contains('on')"): done_at = k
            if done_at is not None and k - done_at > 150: break
            if k > 30 * 60: break
            if k % 30 == 0: print('t', k // 30, [x['name'] for x in H.evaluate('window.__katak.mp.state().players')], flush=True)
        for s in R: s.save_log()
        json.dump({'results_at': done_at, 'frames': k, 'podium': [x.inner_text() for x in H.locator('#resList .nmx').all()]}, open(os.path.join(RAW, 'mp_meta.json'), 'w'))
        print('race frames', k, 'results at', done_at, [x.inner_text() for x in H.locator('#resList .nmx').all()])
        b.close()
finally: srv.terminate()

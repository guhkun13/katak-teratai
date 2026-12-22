from mp_common import *
srv = Srv(8832)
def run(b, world_btn, expect_fixed, expect_world, label):
    def new(w, h, url=srv.url):
        pg = b.new_context(viewport={'width': w, 'height': h}).new_page(); pg.errs = []
        pg.on('pageerror', lambda e: pg.errs.append(str(e))); pg.goto(url); pg.wait_for_timeout(600); return pg
    H = new(900, 500)
    H.click('#mMp'); H.fill('#mpName', 'Bunga'); H.click('#mpCreate')
    chk(f'{label}: room created', wait(H, "document.getElementById('lobby').classList.contains('on')", 25))
    code = st(H)['code']
    chk(f'{label}: master sees ONE button that opens the world map (no chips)', H.locator('[data-act="pickworld"]').count() == 1 and H.locator('[data-wd]').count() == 0)
    if world_btn is not None:
        H.click('[data-act="pickworld"]'); H.wait_for_timeout(300)
        chk(f'{label}: map shows 11 cards (mixed + 10 worlds), none locked', H.is_visible('#worlds') and H.locator('.wcard, .wmix').count() == 11 and H.locator('.wcard.lock').count() == 0)
        if world_btn == 3: H.screenshot(path='q_mp_picker.png')
        H.click(f'[data-w="{world_btn}"]'); H.wait_for_timeout(400)
        chk(f'{label}: back in the lobby with the pick shown', H.is_visible('#lobby') and ['Campur','Sungai','Rawa','Es','Langit','Gunung','Pantai','Jamur','Gurun','Permen','Angkasa'][world_btn+1] in H.inner_text('#lbSet'))
    H.wait_for_timeout(400)
    G = new(390, 760, srv.url + '?room=' + code)
    G.fill('#mpName', 'Budi'); G.click('#mpJoin')
    chk(f'{label}: guest joined', wait(G, "document.getElementById('lobby').classList.contains('on')", 25))
    chk(f'{label}: guest sees the chosen world, no buttons', st(G)['world'] == expect_fixed and G.locator('[data-act="pickworld"]').count() == 0)
    if label.startswith('sky'): H.screenshot(path='q_mp_lobby_world.png'); G.screenshot(path='q_mp_lobby_world_guest.png')
    G.click('[data-act="ready"]'); H.wait_for_timeout(700)
    H.evaluate('window.__katak.mp.setTestLevels(1)'); H.click('[data-act="start"]')
    chk(f'{label}: race starts', wait(H, "window.__katak.mp.state().phase==='race'", 12) and wait(G, "window.__katak.mp.state().phase==='race'", 12))
    sh, sg = st(H), st(G)
    if expect_fixed == -1: expect_world = sh['fixedW']; chk(f'{label}: Campur picks one random world, same on both', 0 <= sh['fixedW'] < 10 and sg['fixedW'] == sh['fixedW'])
    else: chk(f'{label}: both clients play the same world setting', sh['fixedW'] == expect_fixed and sg['fixedW'] == expect_fixed)
    ih, ig = H.evaluate('window.__katak.info()'), G.evaluate('window.__katak.info()')
    chk(f'{label}: scenery is world {expect_world}', ih['world'] == expect_world and ig['world'] == expect_world)
    ph = [(x['i'], x['t']) for x in H.evaluate('window.__katak.pads()')]; pgm = dict((x['i'], x['t']) for x in G.evaluate('window.__katak.pads()'))
    chk(f'{label}: identical river on both', all(pgm.get(i, t) == t for i, t in ph))
    if label.startswith('sky'): H.screenshot(path='q_mp_race_ice.png')
    end = time.time() + 80
    while time.time() < end:
        busy = False
        for pg in (H, G):
            s = st(pg)
            if s['phase'] == 'race' and not s['finished']: busy = True; pg.evaluate('window.__katak.autoJump()')
        if not busy: break
        time.sleep(0.3)
    chk(f'{label}: podium shown', wait(H, "document.getElementById('results').classList.contains('on')", 20) and wait(G, "document.getElementById('results').classList.contains('on')", 20))
    H.click('#resActs [data-act="again"]'); H.wait_for_timeout(1200)
    chk(f'{label}: back in the lobby with the world still set', wait(H, "document.getElementById('lobby').classList.contains('on')", 8) and st(H)['world'] == expect_fixed)
    H.click('[data-act="delete"]'); H.click('[data-act="delete"]'); H.wait_for_timeout(1200)
    chk(f'{label}: no page errors', H.errs == [] and G.errs == []); print(H.errs, G.errs)
try:
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome', headless=True, args=['--no-sandbox'])
        run(b, 3, 3, 3, 'sky world')
        run(b, 4, 4, 4, 'volcano world')
        run(b, 2, 2, 2, 'ice world')
        run(b, None, -1, 0, 'mixed (default)')
        run(b, 1, 1, 1, 'swamp world')
        for w, n in [(5, 'beach'), (6, 'mushroom'), (7, 'desert'), (8, 'candy'), (9, 'space')]: run(b, w, w, w, n + ' world')
        b.close()
finally:
    srv.stop()
summary()

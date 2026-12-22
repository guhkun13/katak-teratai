from mp_common import *
srv = Srv(8821)
try:
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome', headless=True, args=['--no-sandbox'])
        pg = b.new_page(viewport={'width': 900, 'height': 500}); errs = []; logs = []
        pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: logs.append(m.text) if m.type == 'error' else None)
        pg.goto(srv.url); pg.wait_for_timeout(500)
        chk('menu visible', pg.is_visible('#menu') and 'Katak Melompat' in pg.inner_text('#menu'))
        chk('HUD hidden behind menu', not pg.is_visible('#hud'))
        pg.screenshot(path='mp_menu.png')
        pg.click('#mInf'); pg.wait_for_timeout(300)
        chk('adventure: menu gone, HUD visible', (not pg.is_visible('#menu')) and pg.is_visible('#hud'))
        chk('adventure: playable', st(pg)['mode'] == 'inf')
        ok = False
        for _ in range(4):
            pg.wait_for_timeout(1400); ok = pg.evaluate('window.__katak.autoJump()') or ok
        pg.wait_for_timeout(1500)
        chk('adventure: bot jumps advance score', pg.evaluate('window.__katak.info().score') >= 1)
        chk('adventure: no finish pad', not any(x['fin'] for x in pg.evaluate('window.__katak.pads()')))
        pg.click('#homeBtn'); pg.wait_for_timeout(300)
        chk('home button returns to menu', pg.is_visible('#menu'))
        pg.click('#mInf'); pg.wait_for_timeout(300)
        chk('adventure resumes (score kept)', pg.evaluate('window.__katak.info().score') >= 1)
        chk('no page errors', errs == [])
        print(errs, [l for l in logs if 'favicon' not in l][:3])
        b.close()
finally:
    srv.stop()
summary()

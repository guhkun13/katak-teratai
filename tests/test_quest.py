from mp_common import *
srv = Srv(8831)
def bot(pg, cond, t=240):
    end = time.time() + t
    while time.time() < end:
        if pg.evaluate(cond): return True
        pg.evaluate('window.__katak.autoJump()'); time.sleep(__import__('random').uniform(0.2, 1.0))
    return False
try:
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome', headless=True, args=['--no-sandbox'])
        def new(w=900, h=500, init=None):
            ctx = b.new_context(viewport={'width': w, 'height': h}); pg = ctx.new_page(); pg.errs = []
            pg.on('pageerror', lambda e: pg.errs.append(str(e)))
            if init: ctx.add_init_script(init)
            pg.goto(srv.url); pg.wait_for_timeout(500); return pg
        # --- menu fits in every size
        for (w, h) in [(900, 500), (800, 400), (390, 760), (360, 640)]:
            pg = new(w, h)
            ok = all(pg.is_visible(s) for s in ('#mAdv', '#mInf', '#mMp', '#mShop'))
            bb = [pg.evaluate(f"(()=>{{const r=document.querySelector('{s}').getBoundingClientRect();return r.top>=0&&r.bottom<={h}}})()") for s in ('#mAdv', '#mInf', '#mMp', '#mShop')]
            chk(f'menu {w}x{h}: 4 buttons visible and inside the screen', ok and all(bb))
            if (w, h) == (800, 400): pg.screenshot(path='q_menu_800.png')
            if (w, h) == (390, 760): pg.screenshot(path='q_menu_390.png')
        # --- fresh player: only world 1 open
        pg = new()
        pg.click('#mAdv'); pg.wait_for_timeout(300)
        chk('map: opens with 10 world cards', pg.is_visible('#worlds') and pg.locator('.wcard').count() == 10)
        chk('map: worlds 2-10 locked for a new player', pg.locator('.wcard.lock').count() == 9)
        pg.screenshot(path='q_map_fresh.png')
        pg.click('.wcard.w2'); pg.wait_for_timeout(300)
        chk('locked world does not start', pg.is_visible('#worlds') and 'dulu' in pg.inner_text('#toast'))
        pg.click('#worldsX'); chk('map: X goes back to the menu', pg.is_visible('#menu'))
        pg.click('#mAdv'); pg.click('.wcard.w0'); pg.wait_for_timeout(400)
        s = pg.evaluate('window.__katak.quest.state()'); i = pg.evaluate('window.__katak.info()')
        chk('world 1 starts in quest mode', s['mode'] == 'quest' and s['w'] == 0 and s['base'] == 0 and i['world'] == 0)
        chk('HUD says Level 1/5, record chip hidden', '1/5' in pg.inner_text('#lv') and not pg.is_visible('#bs'))
        pads = pg.evaluate('window.__katak.pads()')
        chk('finish pad is at index 40 and only there', [x['i'] for x in pads if x['fin']] in ([40], []) and not any(x['fin'] for x in pads if x['i'] != 40))
        pg.screenshot(path='q_world1_play.png')
        chk('bot reaches the finish gate in world 1', bot(pg, "window.__katak.quest.state().done"))
        pg.wait_for_timeout(1700)
        chk('"world done" screen with Next button', pg.is_visible('#qdone') and pg.is_visible('[data-q="next"]'))
        pg.screenshot(path='q_done_w1.png')
        chk('progress saved: 1 world cleared', pg.evaluate("localStorage.getItem('katak-quest')") == '1')
        pg.click('[data-q="map"]'); pg.wait_for_timeout(300)
        chk('map: world 2 open, worlds 3-10 still locked', pg.locator('.wcard.lock').count() == 8 and pg.is_visible('#worlds'))
        pg.click('.wcard.w1'); pg.wait_for_timeout(400)
        s = pg.evaluate('window.__katak.quest.state()'); i = pg.evaluate('window.__katak.info()')
        chk('world 2 starts at its own base with the swamp look', s['w'] == 1 and s['base'] == 40 and i['world'] == 1 and i['score'] == 40)
        chk('HUD in world 2 still shows Level 1/5', '1/5' in pg.inner_text('#lv'))
        chk('home button in quest returns to the map', (pg.click('#homeBtn'), pg.wait_for_timeout(300), pg.is_visible('#worlds'))[2])
        # reach the end of world 2 -> world 3 opens
        pg.click('.wcard.w1'); pg.wait_for_timeout(300)
        pg.evaluate("window.__katak.restart(window.__katak.quest.state().base + 40 - 4)"); pg.wait_for_timeout(300)
        chk('bot reaches the finish gate in world 2', bot(pg, "window.__katak.quest.state().done"))
        pg.wait_for_timeout(1700)
        chk('after world 2: Next opens world 3', pg.is_visible('[data-q="next"]') and (pg.click('[data-q="next"]'), pg.wait_for_timeout(400), pg.evaluate('window.__katak.info().world'))[2] == 2)
        pg.evaluate("window.__katak.restart(window.__katak.quest.state().base + 40 - 4)"); pg.wait_for_timeout(300)
        chk('bot reaches the finish gate in world 3', bot(pg, "window.__katak.quest.state().done"))
        pg.wait_for_timeout(1700)
        chk('after world 3: Next opens the sky world (world 4)', pg.is_visible('[data-q="next"]') and (pg.click('[data-q="next"]'), pg.wait_for_timeout(400), pg.evaluate('window.__katak.info().world'))[2] == 3)
        pg.evaluate("window.__katak.restart(window.__katak.quest.state().base + 40 - 4)"); pg.wait_for_timeout(300)
        chk('bot reaches the finish gate in world 4', bot(pg, "window.__katak.quest.state().done"))
        pg.wait_for_timeout(1700)
        for w in range(4, 10):
            chk(f'after world {w}: Next opens world {w + 1}', pg.is_visible('[data-q="next"]') and (pg.click('[data-q="next"]'), pg.wait_for_timeout(400), pg.evaluate('window.__katak.info().world'))[2] == w)
            pg.evaluate("window.__katak.restart(window.__katak.quest.state().base + 40 - 4)"); pg.wait_for_timeout(300)
            chk(f'bot reaches the finish gate in world {w + 1}', bot(pg, "window.__katak.quest.state().done"))
            pg.wait_for_timeout(1700)
        chk('after world 10: "tamat" screen offers Tanpa Henti, no Next', pg.is_visible('#qdone') and 'tamat' in pg.inner_text('#qdTitle').lower() and not pg.is_visible('[data-q="next"]') and pg.is_visible('[data-q="inf"]'))
        pg.screenshot(path='q_done_w3.png')
        pg.click('[data-q="inf"]'); pg.wait_for_timeout(400)
        chk('Tanpa Henti starts from there: inf mode, record chip visible, no finish', st(pg)['mode'] == 'inf' and pg.is_visible('#bs') and not any(x['fin'] for x in pg.evaluate('window.__katak.pads()')))
        chk('quest cleared is 10', pg.evaluate("localStorage.getItem('katak-quest')") == '10')
        chk('no page errors (quest run)', pg.errs == []); print(pg.errs)
        # --- Tanpa Henti keeps its record and is separate from Adventure
        pg = new(); pg.click('#mInf'); pg.wait_for_timeout(300)
        for _ in range(4): pg.wait_for_timeout(1400); pg.evaluate('window.__katak.autoJump()')
        pg.wait_for_timeout(1500)
        chk('Tanpa Henti: score grows and record is saved', pg.evaluate('window.__katak.info().score') >= 1 and int(pg.evaluate("localStorage.getItem('katak-best')") or 0) >= 1)
        pg.click('#homeBtn'); pg.wait_for_timeout(300)
        chk('Tanpa Henti: home returns to the menu and the new player still has only world 1', pg.is_visible('#menu') and pg.evaluate("localStorage.getItem('katak-quest')") in (None, '0'))
        # --- migration: an old player with record 130 gets every world
        pg = new(init="localStorage.setItem('katak-best','130')")
        pg.click('#mAdv'); pg.wait_for_timeout(300)
        chk('old player (record 130 = level 17) has worlds 1-4 open (3 done, sky playable, volcano locked)', pg.locator('.wcard.lock').count() == 6 and pg.evaluate('window.__katak.quest.state().cleared') == 3)
        pg = new(init="localStorage.setItem('katak-best','50')")
        pg.click('#mAdv'); pg.wait_for_timeout(300)
        chk('old player (record 50 = level 7) has worlds 1-2 open', pg.locator('.wcard.lock').count() == 8 and pg.evaluate('window.__katak.quest.state().cleared') == 1)
        b.close()
finally:
    srv.stop()
summary()

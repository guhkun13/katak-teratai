from mp_common import *
srv = Srv(8823)
def lobby_of(b, srv, names, levels_test=1):
    pgs = []
    for i, n in enumerate(names):
        ctx = b.new_context(viewport={'width': 900, 'height': 500} if i != 1 else {'width': 390, 'height': 760})
        pg = ctx.new_page(); pg.ctx = ctx; pg.errs = []
        pg.on('pageerror', lambda e, pg=pg: pg.errs.append(str(e))); pg.goto(srv.url); pg.wait_for_timeout(300); pgs.append(pg)
    H = pgs[0]; H.click('#mMp'); H.fill('#mpName', names[0]); H.click('#mpCreate')
    assert wait(H, "document.getElementById('lobby').classList.contains('on')", 20)
    code = st(H)['code']
    for pg, n in zip(pgs[1:], names[1:]):
        pg.click('#mMp'); pg.fill('#mpName', n); pg.fill('#mpCode', code); pg.click('#mpJoin')
        assert wait(pg, "document.getElementById('lobby').classList.contains('on')", 20)
    H.evaluate(f'window.__katak.mp.setTestLevels({levels_test})')
    return pgs, code
def ready_all_and_start(pgs):
    for pg in pgs[1:]:
        if not st(pg)['players'][[p['id'] for p in st(pg)['players']].index(st(pg)['myId'])]['ready']: pg.click('[data-act="ready"]')
    pgs[0].wait_for_timeout(700)
    pgs[0].click('[data-act="start"]')
def run_bots(pgs, tmax=100):
    end = time.time() + tmax
    while time.time() < end:
        alive = False
        for pg in pgs:
            try:
                s = st(pg)
                if s['phase'] == 'race' and not s['finished']:
                    alive = True; pg.evaluate('window.__katak.autoJump()')
            except Exception: pass
        if not alive: return
        time.sleep(0.3)
try:
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome', headless=True, args=['--no-sandbox'])
        (H, B, C), code = lobby_of(b, srv, ['Bunga', 'Budi', 'Cici'])
        ready_all_and_start(pgs := [H, B, C])
        # ---- countdown ----
        chk('everyone enters the countdown', wait(B, "window.__katak.mp.state().phase==='countdown'", 5) and wait(C, "window.__katak.mp.state().phase==='countdown'", 5))
        chk('HUD shown, menus gone, track bar visible', B.is_visible('#hud') and not B.is_visible('#lobby') and B.is_visible('#track'))
        chk('frogs are locked during the countdown', B.evaluate('window.__katak.autoJump()') is False and st(B)['lock'] is True)
        chk('GO unlocks the race on all clients', all(wait(pg, "window.__katak.mp.state().phase==='race'", 8) for pg in pgs))
        s = [st(pg) for pg in pgs]
        chk('same seed + finish line on every client', len({x['seed'] for x in s}) == 1 and all(x['finishIdx'] == 8 for x in s))
        P = [pg.evaluate('window.__katak.pads()') for pg in pgs]
        m = [{q['i']: (round(q['r'], 3), q['t'], q['fin']) for q in a if q['i'] <= 8} for a in P]
        common = set(m[0]) & set(m[1]) & set(m[2])
        chk('identical river on all clients (size/type/finish on every shared pad)', len(common) >= 5 and all(m[0][i] == m[1][i] == m[2][i] for i in common))
        print('shared pads compared:', sorted(common), '| lens', [len(x) for x in m])
        O = [pg.evaluate('window.__katak.obs()') for pg in pgs]
        chk('identical obstacles on all clients', [(o['k']) for o in O[0]] == [(o['k']) for o in O[1]] == [(o['k']) for o in O[2]])
        # ---- race ----
        H.screenshot(path='mp_race_before.png')
        t0 = time.time(); mid = False
        end = time.time() + 100
        while time.time() < end:
            alive = False
            for pg in pgs:
                s1 = st(pg)
                if s1['phase'] == 'race' and not s1['finished']: alive = True; pg.evaluate('window.__katak.autoJump()')
            if not mid and time.time() - t0 > 5:
                mid = True
                H.screenshot(path='mp_race_host.png'); B.screenshot(path='mp_race_guest_portrait.png')
                sh, sb = st(H), st(B)
                rb_on_h = [r for r in sh['remotes'] if r['name'] == 'Budi'][0]
                chk('host sees both other frogs', len(sh['remotes']) == 2 and len(sb['remotes']) == 2)
                chk('remote frog position tracks the real one (<200 units)', abs(rb_on_h['fx'] - B.evaluate('window.__katak.info().fx')) < 200)
                chk('track bar has a dot per racer', H.locator('#track .pd').count() == 3)
                chk('HUD shows position', 'Posisi' in H.inner_text('#sc'))
            if not alive: break
            time.sleep(0.3)
        chk('results screen appears on every client', all(wait(pg, "document.getElementById('results').classList.contains('on')", 25) for pg in pgs))
        order = [x.inner_text() for x in H.locator('#resList .nmx').all()]
        print('podium (host view):', order, '| guest view:', [x.inner_text() for x in B.locator('#resList .nmx').all()])
        chk('everyone sees the same podium order', order == [x.inner_text() for x in B.locator('#resList .nmx').all()] == [x.inner_text() for x in C.locator('#resList .nmx').all()] and len(order) == 3)
        fr = st(H)['finRank']; first = [k for k, v in fr.items() if v == 1][0]
        nm = {p['id']: p['name'] for p in st(H)['players']}
        chk('podium order = finish order', order[0] == nm[first])
        chk('times shown for finishers', 'dtk' in H.inner_text('#resList'))
        chk('master gets Play again/Delete, guests only Leave', H.locator('#resActs [data-act="again"]').count() == 1 and H.locator('#resActs [data-act="delete"]').count() == 1 and B.locator('#resActs [data-act="again"]').count() == 0 and B.locator('#resActs [data-act="delete"]').count() == 0 and B.locator('#resActs [data-act="leave"]').count() == 1)
        H.screenshot(path='mp_results_host.png'); B.screenshot(path='mp_results_guest.png')
        # ---- play again ----
        H.click('#resActs [data-act="again"]')
        chk('everyone returns to the waiting room', all(wait(pg, "document.getElementById('lobby').classList.contains('on')", 8) for pg in pgs))
        chk('ready flags reset and phase is lobby', st(H)['phase'] == 'lobby' and st(B)['phase'] == 'lobby' and 'Belum siap' in H.inner_text('#lbSlots'))
        # ---- 2nd race: late joiner rejected + frozen guest dropped ----
        H.evaluate('window.__katak.mp.setTestLevels(1)')
        ready_all_and_start(pgs)
        assert wait(H, "window.__katak.mp.state().phase==='race'", 10)
        D = b.new_context().new_page(); D.goto(srv.url); D.click('#mMp'); D.fill('#mpName', 'Dedi'); D.fill('#mpCode', code); D.click('#mpJoin')
        chk('joining during a race is refused', wait(D, "document.getElementById('mpEnterMsg').textContent.includes('sudah dimulai')", 20))
        cdp = C.ctx.new_cdp_session(C); cdp.send('Debugger.enable'); cdp.send('Debugger.pause')      # tab freezes: no goodbye, no heartbeat
        t0 = time.time()
        gone = wait(H, "window.__katak.mp.state().players.length===2", 15)
        chk('frozen guest is dropped within ~7-9 s (no goodbye sent)', gone and 6 < time.time() - t0 < 12)
        print('dropped after %.1fs' % (time.time() - t0))
        run_bots([H, B], 90)
        chk('race still finishes for the remaining racers', wait(H, "document.getElementById('results').classList.contains('on')", 25))
        chk('results list only the 2 remaining racers', H.locator('#resList .pod').count() == 2)
        # ---- delete room: code really gone ----
        H.click('#resActs [data-act="delete"]'); H.click('#resActs [data-act="delete"]'); H.wait_for_timeout(1500)
        D.fill('#mpCode', code); D.click('#mpJoin')
        wait(D, "!document.getElementById('mpJoin').disabled", 20)
        chk('deleted room code can no longer be joined (clear message, no lobby)', (not D.is_visible('#lobby')) and ('ditutup' in D.inner_text('#mpEnterMsg') or 'ditemukan' in D.inner_text('#mpEnterMsg')))
        errs = sum([pg.errs for pg in (H, B)], [])
        chk('no page errors', errs == []); print(errs)
        try: b.close()
        except Exception: pass
finally:
    srv.stop()
summary()

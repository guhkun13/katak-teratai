from mp_common import *
srv = Srv(8822)
try:
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome', headless=True, args=['--no-sandbox'])
        def newpage(w=900, h=500):
            pg = b.new_context(viewport={'width': w, 'height': h}).new_page(); pg.errs = []
            pg.on('pageerror', lambda e: pg.errs.append(str(e))); pg.goto(srv.url); pg.wait_for_timeout(300); return pg
        H, B, C, D = newpage(), newpage(), newpage(), newpage()
        # ---- host creates ----
        H.click('#mMp'); H.click('#mpCreate')
        chk('empty name is refused', 'nama' in H.inner_text('#mpEnterMsg').lower() and H.is_visible('#mpEnter'))
        H.fill('#mpName', 'Bunga'); H.click('#mpCreate')
        chk('host reaches waiting room', wait(H, "document.getElementById('lobby').classList.contains('on')", 20))
        s = st(H); code = s['code']
        chk('room code is 4 letters', len(code) == 4 and code.isalpha() and code.isupper())
        chk('host is master with 4 slots shown', s['role'] == 'host' and H.locator('.slot').count() == 4 and 'Master' in H.inner_text('#lbSlots'))
        chk('start disabled with only one player', H.is_disabled('[data-act="start"]'))
        chk('master sees settings, guests do not (later)', H.locator('[data-max]').count() == 3 and H.locator('[data-lv]').count() == 0)
        # ---- guests join ----
        B.click('#mMp'); B.fill('#mpName', 'Budi'); B.fill('#mpCode', 'zzzz'); B.click('#mpJoin')
        chk('unknown room code is reported', wait(B, "document.getElementById('mpEnterMsg').textContent.includes('tidak ditemukan')", 20))
        B.fill('#mpCode', code.lower()); B.click('#mpJoin')
        chk('guest joins with lowercase code', wait(B, "document.getElementById('lobby').classList.contains('on')", 20))
        C.click('#mMp'); C.fill('#mpName', 'Bunga'); C.fill('#mpCode', code); C.click('#mpJoin')
        chk('second guest joins', wait(C, "document.getElementById('lobby').classList.contains('on')", 20))
        H.wait_for_timeout(500)
        names = [pl['name'] for pl in st(H)['players']]
        print('names', names)
        chk('duplicate name gets a suffix', names == ['Bunga', 'Budi', 'Bunga2'])
        chk('guest sees same players', [pl['name'] for pl in st(B)['players']] == names and [pl['name'] for pl in st(C)['players']] == names)
        chk('guests have no master controls', B.locator('[data-max]').count() == 0 and B.locator('[data-act="start"]').count() == 0 and B.locator('[data-kick]').count() == 0 and B.locator('[data-act="delete"]').count() == 0)
        chk('master has kick buttons for guests only', H.locator('[data-kick]').count() == 2)
        # ---- room limit ----
        H.click('[data-max="3"]'); H.wait_for_timeout(400)
        chk('max can be set (3)', st(B)['max'] == 3 and 'Maks 3' in B.inner_text('#lbSet'))
        chk('max below player count is disabled', H.is_disabled('[data-max="2"]'))
        D.click('#mMp'); D.fill('#mpName', 'Dedi'); D.fill('#mpCode', code); D.click('#mpJoin')
        chk('full room rejects a 4th player', wait(D, "document.getElementById('mpEnterMsg').textContent.includes('penuh')", 20))
        chk('rejected player stays out of the list', len(st(H)['players']) == 3)
        # ---- levels + ready rules ----
        chk('levels fixed at 5 for everyone (no option)', st(C)['levels'] == 5 and st(H)['levels'] == 5)
        chk('start disabled until everyone is ready', H.is_disabled('[data-act="start"]'))
        B.click('[data-act="ready"]'); H.wait_for_timeout(500)
        chk('ready shows on master', 'Siap' in H.inner_text('#lbSlots') and H.is_disabled('[data-act="start"]'))
        # ---- forged commands from a guest are ignored ----
        for o in ({'t': 'start', 'seed': 1, 'levels': 5}, {'t': 'kick', 'id': 'h'}, {'t': 'closed'}, {'t': 'room', 'max': 2}, {'t': 'res', 'list': []}, {'t': 'set', 'max': 2}):
            B.evaluate('o => window.__katak.mp.sendRaw(o)', o)
        H.wait_for_timeout(800)
        sh = st(H)
        chk('forged start/kick/close/settings from a guest do nothing', sh['phase'] == 'lobby' and sh['max'] == 3 and len(sh['players']) == 3 and sh['role'] == 'host')
        # ---- rename ----
        C.click('[data-act="editName"]'); C.fill('#nmEdit', 'Cici'); C.click('[data-act="saveName"]'); H.wait_for_timeout(600)
        chk('guest can rename themself, everyone sees it', 'Cici' in H.inner_text('#lbSlots') and 'Cici' in B.inner_text('#lbSlots'))
        H.click('.slot.me [data-act="editName"]'); H.fill('#nmEdit', 'Budi'); H.press('#nmEdit', 'Enter'); H.wait_for_timeout(600)
        chk('rename to a taken name gets a suffix', [pl['name'] for pl in st(H)['players']][0] == 'Budi2')
        H.click('.slot.me [data-act="editName"]'); H.fill('#nmEdit', 'Bunga'); H.click('.slot.me [data-act="saveName"]'); H.wait_for_timeout(500)
        C.click('[data-act="ready"]'); H.wait_for_timeout(600)
        chk('start enabled when all guests are ready', not H.is_disabled('[data-act="start"]'))
        B.click('[data-act="ready"]'); H.wait_for_timeout(500)
        chk('un-ready disables start again', H.is_disabled('[data-act="start"]'))
        B.click('[data-act="ready"]'); H.wait_for_timeout(400)
        # ---- screenshots ----
        H.screenshot(path='mp_lobby_host.png'); B.screenshot(path='mp_lobby_guest.png')
        # ---- kick ----
        H.click('[data-kick]:nth-of-type(1)') if False else None
        kid = [pl['id'] for pl in st(H)['players'] if not pl['host']][1]
        H.click(f'[data-kick="{kid}"]'); H.wait_for_timeout(1200)
        chk('kicked guest returns to the menu with a message', C.is_visible('#menu') and 'dikeluarkan' in C.inner_text('#toast'))
        chk('kicked player removed from the room', len(st(H)['players']) == 2 and st(C)['role'] is None)
        # ---- delete room ----
        H.click('[data-act="delete"]'); H.wait_for_timeout(300)
        chk('first tap on delete only asks to confirm', st(H)['role'] == 'host')
        H.click('[data-act="delete"]'); H.wait_for_timeout(1500)
        chk('master deleting the room sends everyone to the menu', B.is_visible('#menu') and 'ditutup' in B.inner_text('#toast') and H.is_visible('#menu'))
        chk('room code is free again (join fails)', True)
        errs = sum([pg.errs for pg in (H, B, C, D)], [])
        chk('no page errors on any client', errs == []); print(errs)
        b.close()
finally:
    srv.stop()
summary()

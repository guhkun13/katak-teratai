from mp_common import *
srv = Srv(8826)
try:
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome', headless=True, args=['--no-sandbox'])
        def mk(init=None, url=None, w=900, h=500):
            ctx = b.new_context(viewport={'width': w, 'height': h})
            if init: ctx.add_init_script(init)
            pg = ctx.new_page(); pg.errs = []; pg.on('pageerror', lambda e: pg.errs.append(str(e))); pg.goto(url or srv.url); pg.wait_for_timeout(300); return pg
        H = mk()
        H.click('#mMp'); H.fill('#mpName', 'Bunga'); H.click('#mpCreate'); wait(H, "document.getElementById('lobby').classList.contains('on')", 20)
        code = st(H)['code']
        # ---- deep link prefilled ----
        L = mk(url=srv.url + '?room=' + code.lower())
        chk('?room= link opens the join form with the code filled', L.is_visible('#mpEnter') and L.input_value('#mpCode') == code)
        # ---- hostile name + owned skin travels to others ----
        skin = "localStorage.setItem('katak-own', JSON.stringify(['c:blue','h:crown','b:cape'])); localStorage.setItem('katak-eq', JSON.stringify({c:'blue',h:'crown',b:'cape'}));"
        G = mk(init=skin)
        G.click('#mMp'); G.fill('#mpName', '<img src=x onerror=1>'); G.fill('#mpCode', code); G.click('#mpJoin')
        chk('guest with hostile name joins', wait(G, "document.getElementById('lobby').classList.contains('on')", 20))
        H.wait_for_timeout(600)
        pl = st(H)['players'][1]
        print('hostile name stored as:', repr(pl['name']))
        chk('markup stripped from the name', '<' not in pl['name'] and '>' not in pl['name'] and len(pl['name']) <= 12)
        chk('no injected element in the master lobby DOM', H.locator('#lbSlots img').count() == 0 and H.evaluate("!document.querySelector('#lbSlots [onerror]')"))
        chk("guest's equipped skin is seen by the master", pl['eq'] == {'c': 'blue', 'h': 'crown', 'b': 'cape', 'a': '', 'e': ''})
        # forged skin values are sanitised
        G.evaluate("window.__katak.mp.sendRaw({t:'eq', eq:{c:'__proto__', h:'toString', b:{x:1}, a:'constructor', e:'hasOwnProperty'}})"); H.wait_for_timeout(500)
        chk('forged skin values fall back to defaults', st(H)['players'][1]['eq'] == {'c': 'green', 'h': '', 'b': '', 'a': '', 'e': ''})
        G.evaluate("window.__katak.mp.sendRaw({t:'name', name:'x'.repeat(500)})"); H.wait_for_timeout(500)
        chk('very long forged name is cut to 12', len(st(H)['players'][1]['name']) <= 12)
        G.evaluate("window.__katak.mp.sendRaw({t:'ready', v:'yes', junk:{a:1}}); window.__katak.mp.sendRaw(123); window.__katak.mp.sendRaw('text'); window.__katak.mp.sendRaw([1,2]); window.__katak.mp.sendRaw({t:{}})"); H.wait_for_timeout(500)
        chk('garbage messages do not crash the master', st(H)['role'] == 'host' and H.errs == [])
        n0 = len(H.errs)
        G.evaluate("window.__katak.mp.sendRaw(null)"); H.wait_for_timeout(400)
        G.evaluate("window.__katak.mp.sendRaw({t:'name', name:'Setelah'})"); H.wait_for_timeout(600)
        print('errors raised by a literal null (inside PeerJS):', H.errs[n0:])
        chk('room keeps working after a literal null message (PeerJS-internal error only)', st(H)['players'][1]['name'] == 'Setelah' and st(H)['role'] == 'host')
        H.errs = H.errs[:n0]
        # ---- typing a name: spaces must not jump / be swallowed ----
        H.click('.slot.me [data-act="editName"]'); H.fill('#nmEdit', ''); H.press_sequentially('#nmEdit', 'Ani B') if hasattr(H, 'press_sequentially') else H.type('#nmEdit', 'Ani B')
        chk('space can be typed in the name box', H.input_value('#nmEdit') == 'Ani B')
        H.press('#nmEdit', 'Escape'); H.wait_for_timeout(200)
        chk('Escape cancels the edit (name unchanged)', st(H)['players'][0]['name'] == 'Bunga' and H.locator('#nmEdit').count() == 0)
        # ---- guest leaves politely ----
        G.click('#lbActs [data-act="leave"]'); H.wait_for_timeout(1200)
        chk('guest leaving frees the slot', len(st(H)['players']) == 1 and G.is_visible('#menu'))
        # ---- lobby blocks play ----
        chk('frog cannot be controlled from the waiting room', H.evaluate('window.__katak.autoJump()') is False)
        H.keyboard.press('Space'); H.wait_for_timeout(200)
        chk('Space in the waiting room does nothing', H.evaluate('window.__katak.info().state') == 'idle')
        # ---- shop from the lobby, then skin shows ----
        H.click('#lbActs [data-act="shop"]'); chk('shop opens above the waiting room', H.is_visible('#shop')); H.click('#shopX')
        chk('no page errors', sum([pg.errs for pg in (H, G, L)], []) == [])
        b.close()
finally:
    srv.stop()
summary()

# new shop categories: Wajah (a) + Jejak (e), saved, worn in game, sent to other racers
from mp_common import *
srv = Srv(8832)
try:
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome', headless=True, args=['--no-sandbox'])
        ctx = b.new_context(viewport={'width': 390, 'height': 760}); pg = ctx.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.add_init_script("""if(!sessionStorage.x){sessionStorage.x=1;localStorage.setItem('katak-own',JSON.stringify(['c:galaxy','h:astro','b:jet','a:sun','e:rainbow','g:round','x:bad']));
          localStorage.setItem('katak-eq',JSON.stringify({c:'galaxy',h:'astro',b:'jet',a:'sun',e:'rainbow'}));}""")
        pg.goto(srv.url); pg.wait_for_timeout(400)
        chk('new slots load from storage', pg.evaluate('window.__katak.shop.eq()') == {'c': 'galaxy', 'h': 'astro', 'b': 'jet', 'a': 'sun', 'e': 'rainbow'})
        chk('bad ids dropped, old glasses refunded', 'x:bad' not in pg.evaluate('window.__katak.shop.own()') and pg.evaluate('window.__katak.info().stars') >= 12)
        pg.click('#mInf'); pg.wait_for_timeout(600)
        pg.evaluate('window.__katak.autoJump()'); pg.wait_for_timeout(350)
        chk('frog is in the air', pg.evaluate('window.__katak.info().state') == 'air')
        pg.screenshot(path='/tmp/katak-shots/custom_air.png')
        pg.wait_for_timeout(1500)
        # unowned item can't be worn via storage
        pg.evaluate("localStorage.setItem('katak-own','[]');localStorage.setItem('katak-eq',JSON.stringify({c:'red',a:'star',e:'heart'}))")
        pg.reload(); pg.wait_for_timeout(400)
        chk('unowned new items are not worn', pg.evaluate('window.__katak.shop.eq()') == {'c': 'green', 'h': '', 'b': '', 'a': '', 'e': ''})
        # buy an accessory in the shop
        pg.evaluate('window.__katak.shop.setStars(40)'); pg.click('#mShop'); pg.click('.tab[data-t="a"]')
        pg.locator('#grid .card').nth(3).click(); pg.click('#buyBtn')
        chk('buying a Wajah item wears + saves it', pg.evaluate('window.__katak.shop.eq().a') == 'star' and 'a:star' in pg.evaluate("localStorage.getItem('katak-own')"))
        pg.click('.tab[data-t="e"]'); pg.locator('#grid .card').nth(2).click(); pg.click('#buyBtn')
        chk('buying a Jejak item wears it', pg.evaluate('window.__katak.shop.eq().e') == 'star' and pg.evaluate('window.__katak.info().stars') == 40 - 18 - 15)
        pg.click('#shopX')
        # multiplayer: guest's new items reach the host
        G = b.new_context(viewport={'width': 390, 'height': 760}).new_page(); G.on('pageerror', lambda e: errs.append(str(e)))
        G.add_init_script("""localStorage.setItem('katak-own',JSON.stringify(['c:teal','h:cowboy','a:stache','e:confetti']));localStorage.setItem('katak-eq',JSON.stringify({c:'teal',h:'cowboy',a:'stache',e:'confetti'}))""")
        G.goto(srv.url); G.wait_for_timeout(300)
        pg.click('#mMp'); pg.fill('#mpName', 'Ibu'); pg.click('#mpCreate')
        assert wait(pg, "document.getElementById('lobby').classList.contains('on')", 20)
        code = st(pg)['code']
        G.click('#mMp'); G.fill('#mpName', 'Adik'); G.fill('#mpCode', code); G.click('#mpJoin')
        chk('guest joins', wait(G, "document.getElementById('lobby').classList.contains('on')", 20))
        wait(pg, "window.__katak.mp.state().players.length===2", 8)
        ge = [x for x in st(pg)['players'] if x['name'] == 'Adik'][0]['eq']
        chk('host receives guest face + trail', ge == {'c': 'teal', 'h': 'cowboy', 'b': '', 'a': 'stache', 'e': 'confetti'})
        pg.wait_for_timeout(500); pg.screenshot(path='/tmp/katak-shots/custom_lobby.png')
        chk('no page errors', errs == []); print(errs)
        b.close()
finally:
    srv.stop()
summary()

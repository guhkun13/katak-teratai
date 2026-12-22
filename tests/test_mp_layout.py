from mp_common import *
srv = Srv(8825)
SIZES = [(900, 500), (800, 400), (390, 760), (360, 640)]
def inview(pg, sel):
    r = pg.evaluate("""s => { const e = document.querySelector(s); if (!e) return null; const r = e.getBoundingClientRect(); return [r.left, r.top, r.right, r.bottom, innerWidth, innerHeight]; }""", sel)
    return r and r[0] >= -1 and r[1] >= -1 and r[2] <= r[4] + 1 and r[3] <= r[5] + 1
try:
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome', headless=True, args=['--no-sandbox'])
        for (w, h) in SIZES:
            mk = lambda: (lambda pg: (pg.goto(srv.url), pg.wait_for_timeout(250), pg)[2])(b.new_context(viewport={'width': w, 'height': h}).new_page())
            H = mk(); gs = [mk(), mk(), mk()]
            H.click('#mMp'); chk(f'{w}x{h} entry form fits: create+join buttons', inview(H, '#mpCreate') and inview(H, '#mpJoin'))
            H.fill('#mpName', 'Bunga Panjang1'); H.click('#mpCreate'); wait(H, "document.getElementById('lobby').classList.contains('on')", 20)
            code = st(H)['code']
            for i, g in enumerate(gs):
                g.click('#mMp'); g.fill('#mpName', ['Budi', 'Cici', 'Dedi'][i]); g.fill('#mpCode', code); g.click('#mpJoin'); wait(g, "document.getElementById('lobby').classList.contains('on')", 20)
            for g in gs: g.click('[data-act="ready"]')
            H.wait_for_timeout(700)
            chk(f'{w}x{h} host: Start button fully visible & enabled', inview(H, '[data-act="start"]') and not H.is_disabled('[data-act="start"]'))
            chk(f'{w}x{h} host: Delete button fully visible', inview(H, '#lbActs [data-act="delete"]'))
            chk(f'{w}x{h} guest: Ready + Leave visible', inview(gs[0], '#lbActs [data-act="ready"]') and inview(gs[0], '#lbActs [data-act="leave"]'))
            chk(f'{w}x{h} four player slots all rendered', H.locator('.slot').count() == 4 and H.locator('.slot.empty').count() == 0)
            chk(f'{w}x{h} room code visible', inview(H, '#lbCode'))
            H.screenshot(path=f'mp_lay_lobby_{w}x{h}.png')
            for pg in [H] + gs: pg.context.close()
        b.close()
finally:
    srv.stop()
summary()

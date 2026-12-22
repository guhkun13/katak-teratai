# the frog shop: outfits change to the beat; plus the 10-world map
import sys
from lib import *
srv = server(8960); url = 'http://127.0.0.1:8960/index.html'
SEQ = [('c', 'pink'), ('c', 'galaxy'), ('c', 'teal'), ('h', 'cowboy'), ('h', 'astro'), ('h', 'shroom'), ('h', 'crown'),
       ('b', 'cape'), ('b', 'tutu'), ('b', 'jet'), ('a', 'sun'), ('a', 'star'), ('a', 'stache'), ('e', 'heart'), ('e', 'rainbow')]
try:
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
        ctx = b.new_context(viewport={'width': 540, 'height': 960}, device_scale_factor=2)
        ctx.add_init_script(seed_js(quest=10)); ctx.add_init_script(VT); ctx.add_init_script(HIDE_HINT)
        pg = ctx.new_page(); pg.goto(url); pg.wait_for_timeout(700)
        pg.evaluate('window.__katak.shop.setStars(128)')
        pg.click('#mShop'); pg.wait_for_timeout(400)
        s = Shot(pg, 'shop'); s.freeze()
        def fr(k):
            for _ in range(k): s.step(); s.snap(info=False)
        fr(30)
        cur = 'c'
        for t, k in SEQ:
            if t != cur: pg.click(f'.tab[data-t="{t}"]'); cur = t; fr(4)
            pg.click(f'#grid .card[data-k="{k}"]'); fr(11 if t != 'e' else 40)
        fr(20)
        print('shop frames', s.n)
        # the world map
        b.close()
finally: srv.terminate()

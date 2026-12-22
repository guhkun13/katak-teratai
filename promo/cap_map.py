# the 10-world map, all unlocked
from lib import *
srv = server(8961); url = 'http://127.0.0.1:8961/index.html'
try:
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
        ctx = b.new_context(viewport={'width': 540, 'height': 960}, device_scale_factor=2)
        ctx.add_init_script(seed_js(quest=10, eq={'c': 'green', 'h': 'crown'})); ctx.add_init_script(VT)
        pg = ctx.new_page(); pg.goto(url); pg.wait_for_timeout(700)
        pg.click('#mAdv'); pg.wait_for_timeout(100)
        m = Shot(pg, 'map'); m.freeze()
        for _ in range(105): m.step(); m.snap(info=False)
        print('map frames', m.n)
        b.close()
finally: srv.terminate()

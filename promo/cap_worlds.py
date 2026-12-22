# one clip per world, level 4 (mechanics on, daytime). usage: cap_worlds.py <world 0-9> [seconds]
import sys, random
from lib import *
w = int(sys.argv[1]); secs = float(sys.argv[2]) if len(sys.argv) > 2 else 7
OUTFIT = [
    {'c': 'green', 'h': 'flower'}, {'c': 'brown', 'h': 'cap', 'b': 'overall'}, {'c': 'snow', 'h': 'beanie', 'b': 'scarf'},
    {'c': 'blue', 'b': 'cape', 'a': 'round', 'e': 'star'}, {'c': 'red', 'h': 'wizard'}, {'c': 'teal', 'h': 'beach', 'b': 'ring', 'a': 'sun'},
    {'c': 'green', 'h': 'shroom', 'e': 'bubble'}, {'c': 'orange', 'h': 'cowboy', 'a': 'stache'}, {'c': 'pink', 'h': 'candy', 'b': 'tutu', 'e': 'heart'},
    {'c': 'galaxy', 'h': 'astro', 'b': 'jet', 'e': 'rainbow'}]
port = 8900 + w; srv = server(port)
try:
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
        ctx = b.new_context(viewport={'width': 540, 'height': 960}, device_scale_factor=2)
        ctx.add_init_script(seed_js(quest=10, eq=OUTFIT[w])); ctx.add_init_script(VT); ctx.add_init_script(HIDE_HINT)
        pg = ctx.new_page(); pg.goto(f'http://127.0.0.1:{port}/index.html'); pg.wait_for_timeout(700)
        pg.click('#mAdv'); pg.wait_for_timeout(400); pg.click(f'.wcard[data-w="{w}"]'); pg.wait_for_timeout(3200)
        pg.evaluate(f'window.__katak.restart({(w * 5 + 3) * 8})')
        s = Shot(pg, f'world{w}'); s.freeze()
        for _ in range(20): s.step()                      # let the pop-in settle
        bot = Bot(pg, noise=0.0, wait=(10, 22), rnd=random.Random(w))
        for _ in range(int(secs * FPS)):
            bot.tick(); s.step(); s.snap()
        s.save_log(); b.close()
finally: srv.terminate()
print('world', w, 'frames', s.n)

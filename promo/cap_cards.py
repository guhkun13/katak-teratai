# frog portraits (shop preview) for the end card, then the end card itself
import base64
from lib import *
from overlays import CSS, render, OUT
FAM = [('Ayah', {'c': 'blue', 'h': 'cowboy', 'a': 'stache', 'e': 'star'}), ('Ibu', {'c': 'purple', 'h': 'beach', 'b': 'tutu', 'e': 'heart'}),
       ('Kakak', {'c': 'galaxy', 'h': 'astro', 'b': 'jet', 'e': 'rainbow'}), ('Adik', {'c': 'yellow', 'h': 'party', 'b': 'ring', 'a': 'sun', 'e': 'confetti'})]
srv = server(8970); url = 'http://127.0.0.1:8970/index.html'
try:
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for n, eq in FAM:
            ctx = b.new_context(viewport={'width': 540, 'height': 960}, device_scale_factor=2)
            ctx.add_init_script(seed_js(eq=eq)); pg = ctx.new_page(); pg.goto(url); pg.wait_for_timeout(500)
            pg.click('#mShop'); pg.wait_for_timeout(900); pg.locator('#prev').screenshot(path=os.path.join(OUT, f'frog_{n}.png')); ctx.close()
        pg = b.new_page(viewport={'width': 1080, 'height': 1920})
        img = lambda n: 'data:image/png;base64,' + base64.b64encode(open(os.path.join(OUT, f'frog_{n}.png'), 'rb').read()).decode()
        cards = ''.join(f'<div class="fc"><img src="{img(n)}"><div class="fn">{n}</div></div>' for n, _ in FAM)
        body = f"""<style>
        .bg{{position:absolute;inset:0;background:linear-gradient(#8fd8ff 0%,#d9f4ff 38%,#5fd0c4 38.2%,#1f86a0 100%)}}
        .t{{position:absolute;top:170px;width:100%;text-align:center;font-weight:700;font-size:100px;color:#17535f;text-shadow:0 6px 0 #fff}}
        .grid{{position:absolute;top:350px;left:140px;right:140px;display:grid;grid-template-columns:1fr 1fr;gap:34px}}
        .fc{{background:#fff;border-radius:40px;padding:14px;box-shadow:0 10px 0 rgba(0,40,60,.25)}} .fc img{{width:100%;border-radius:28px;display:block}}
        .fn{{text-align:center;font-weight:700;font-size:52px;color:#17535f;margin-top:4px}}
        .f{{position:absolute;top:1150px;width:100%;text-align:center;font-weight:700;font-size:56px;color:#fff;text-shadow:0 4px 0 rgba(0,40,60,.4)}}
        .u{{position:absolute;top:1270px;left:50%;transform:translateX(-50%);background:#ffd23c;color:#5a3a00;border-radius:999px;padding:26px 50px;font-weight:700;font-size:50px;white-space:nowrap;box-shadow:0 10px 0 rgba(120,80,0,.35)}}
        .s{{position:absolute;top:1430px;width:100%;text-align:center;font-weight:600;font-size:44px;color:#e8fbff}}
        </style><div class="bg"></div><div class="t">🐸 Katak Melompat</div><div class="grid">{cards}</div>
        <div class="f">Gratis • Tanpa install • Main di HP</div><div class="u">guhkun13.github.io/katak-melompat</div><div class="s">Buka di browser, langsung main! 👆</div>"""
        render(pg, 'endcard', body)
        b.close()
finally: srv.terminate()
print('ok')

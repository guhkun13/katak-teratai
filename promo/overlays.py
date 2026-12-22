# renders all text overlays + end card as transparent 1080x1920 PNGs (HTML -> Chrome, Fredoka like the game)
import os, json
from lib import *
OUT = os.path.join(RAW, 'ov'); os.makedirs(OUT, exist_ok=True)
CSS = """<link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@500;600;700&display=swap" rel="stylesheet">
<style>html,body{margin:0;width:1080px;height:1920px;background:transparent;font-family:Fredoka,sans-serif;overflow:hidden}
.pill{position:absolute;left:50%;transform:translateX(-50%);background:#fff;color:#17535f;border-radius:999px;padding:26px 54px;
 font-weight:700;text-align:center;box-shadow:0 10px 0 rgba(0,40,60,.22),0 18px 40px rgba(0,0,0,.25);white-space:nowrap;line-height:1.1}
.sub{position:absolute;left:50%;transform:translateX(-50%);background:#17535f;color:#fff;border-radius:999px;padding:14px 36px;font-weight:600;white-space:nowrap}
.chip{position:absolute;color:#fff;border-radius:999px;padding:8px 26px;font-weight:700;font-size:44px;box-shadow:0 6px 0 rgba(0,0,0,.2);border:4px solid #fff}
.badge{position:absolute;background:#ff5f3c;color:#fff;border-radius:20px;padding:6px 22px;font-weight:700;font-size:44px;transform:rotate(-8deg);box-shadow:0 6px 0 rgba(0,0,0,.2);border:4px solid #fff}
.wl{position:absolute;left:50%;transform:translateX(-50%);background:rgba(255,255,255,.96);color:#17535f;border-radius:36px;padding:20px 44px;font-weight:700;font-size:72px;white-space:nowrap;box-shadow:0 10px 0 rgba(0,40,60,.22)}
.mech{position:absolute;left:50%;transform:translateX(-50%);background:#ffd23c;color:#5a3a00;border-radius:999px;padding:14px 40px;font-weight:700;font-size:54px;white-space:nowrap;box-shadow:0 8px 0 rgba(120,80,0,.3)}
</style>"""
def render(pg, name, body):
    pg.set_content(f'<html><head>{CSS}</head><body>{body}</body></html>')
    pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(250)
    pg.screenshot(path=os.path.join(OUT, name + '.png'), omit_background=True)
def pill(txt, y, size=92, sub=None):
    h = f'<div class="pill" style="top:{y}px;font-size:{size}px">{txt}</div>'
    if sub: h += f'<div class="sub" style="top:{y + size * 1.1 + 90}px;font-size:{int(size * 0.5)}px">{sub}</div>'
    return h
WORLDS = [('🌊', 'Sungai', None), ('🌳', 'Rawa Bakau', None), ('❄️', 'Sungai Es', None), ('☁️', 'Langit', None), ('🌋', 'Gunung Api', None),
          ('🏖️', 'Pantai', 'Penyu bisa menyelam!'), ('🍄', 'Hutan Jamur', 'Jamur memantul!'), ('🏜️', 'Gurun', 'Angin mendorong!'),
          ('🍭', 'Negeri Permen', 'Jeli kenyal!'), ('🚀', 'Luar Angkasa', 'Gravitasi rendah!')]
FAMC = {'Ayah': '#3f84d4', 'Ibu': '#8a5ed6', 'Kakak': '#3d2f85', 'Adik': '#e0a500'}
if __name__ == '__main__':
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = b.new_page(viewport={'width': 1080, 'height': 1920})
        # video 1
        render(pg, 'v1_hook', pill('Main bareng<br>sekeluarga? 🐸', 300, 104) )
        render(pg, 'v1_hook2', pill('Bisa! 🎉', 1450, 120))
        render(pg, 'v1_code', pill('1 kode room,<br>semua HP ikut! 📱', 1480, 84))
        render(pg, 'v1_race', pill('Siapa paling cepat? 🏁', 905, 80))
        render(pg, 'v1_again', pill('Main lagi? 🔁', 1560, 96))
        chips = ''.join(f'<div class="chip" style="left:{30 + (i % 2) * 540}px;top:{860 + (i // 2) * 960 - 0}px;background:{FAMC[n]}">{n}</div>' for i, n in enumerate(FAMC))
        render(pg, 'v1_chips', chips)
        # video 2
        render(pg, 'v2_hook', pill('Sekarang ada<br>10 dunia! 🗺️', 260, 104))
        for i, (ic, n, mech) in enumerate(WORLDS):
            h = f'<div class="wl" style="top:1330px">{ic} {i + 1}. {n}</div>'
            if mech: h += f'<div class="badge" style="left:120px;top:1270px">BARU!</div><div class="mech" style="top:1490px">{mech}</div>'
            render(pg, f'v2_w{i}', h)
        render(pg, 'v2_more', pill('Makin seru! 🤩', 1450, 100))
        # video 3
        render(pg, 'v3_hook', pill('Katakmu, gayamu! 🎩', 1500, 92))
        render(pg, 'v3_items', pill('45 barang lucu', 1500, 86, sub='topi • baju • kacamata • jejak'))
        render(pg, 'v3_trail', pill('Jejak pelangi! 🌈', 300, 96))
        render(pg, 'v3_stars', pill('Kumpulkan ⭐, beli sendiri', 1500, 76))
        # teaser
        render(pg, 'v4_hook', pill('Katak Melompat<br>makin seru! 🐸', 300, 100))
        render(pg, 'v4_mp', pill('Lomba sekeluarga 🏁', 905, 80))
        render(pg, 'v4_worlds', pill('10 dunia 🗺️', 300, 100))
        render(pg, 'v4_style', pill('Dandani katakmu 🎩', 1500, 86))
        b.close()
    print('overlays in', OUT)

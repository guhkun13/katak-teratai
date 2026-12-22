# usage: build_videos.py [v1 v2 v3 v4]
import sys
from compose import *
END = Still(os.path.join(RAW, 'ov', 'endcard.png'))
GO = 81                                               # countdown 3-2-1 = 3 x 0.9 s, GO at 2.7 s
def race():
    meta = json.load(open(os.path.join(RAW, 'mp_meta.json'))); return meta['results_at']
GRID = ['mp_host', 'mp_Ibu', 'mp_Kakak', 'mp_Adik']
def v1():
    res = race(); span = res - GO - 10; sp = max(1.0, span / (11 * FPS))
    lob = frames('mp_lobby')
    render('1-lomba-sekeluarga', [
        (Grid(GRID, GO + int(span * 0.55)), 3.0, [('v1_chips', 0, 3), ('v1_hook', 0.1, 3), ('v1_hook2', 1.1, 3)]),
        (Seq('mp_lobby', 10, (len(lob) - 10) / (5.5 * FPS)), 5.5, [('v1_code', 0.5, 5.5)]),
        (Seq('mp_host', 0), 3.2, []),
        (Grid(GRID, GO + 8, sp), 11.0, [('v1_chips', 0, 11), ('v1_race', 0.3, 2.8)]),
        (Seq('mp_host', res), 4.0, [('v1_again', 1.2, 4)]),
        (END, 3.5, [])])
def v2():
    segs = [(Seq('map', 0), 3.0, [('v2_hook', 0.15, 3)])]
    for w in range(10): segs.append((Seq(f'world{w}', best_window(f'world{w}', 2.3, 5)), 2.3, [(f'v2_w{w}', 0.05, 2.3)]))
    segs.append((END, 3.5, []))
    render('2-sepuluh-dunia', segs)
def v3():
    sh = frames('shop'); d = len(sh) / FPS
    render('3-dandani-katakmu', [
        (Seq('shop', 0), d, [('v3_hook', 0.1, 3.0), ('v3_items', 3.2, d)]),
        (Seq('world9', best_window('world9', 5, 5)), 5.0, [('v3_trail', 0.2, 2.5), ('v3_stars', 2.7, 5)]),
        (END, 3.5, [])])
def v4():
    res = race(); span = res - GO - 10
    segs = [(Grid(GRID, GO + int(span * 0.3)), 2.5, [('v1_chips', 0, 2.5), ('v4_hook', 0.1, 2.5)]),
            (Grid(GRID, GO + int(span * 0.7)), 2.5, [('v1_chips', 0, 2.5), ('v4_mp', 0.1, 2.5)])]
    for w in range(10): segs.append((Seq(f'world{w}', best_window(f'world{w}', 0.4, 20)), 0.4, [('v4_worlds', 0.05 if w == 0 else -1, 0.4 if w < 9 else 0.3)]))
    segs.append((Seq('shop', 30, 2.0), 3.0, [('v4_style', 0.1, 3)]))
    segs.append((END, 3.0, []))
    render('4-teaser-15dtk', segs)
for v in (sys.argv[1:] or ['v1', 'v2', 'v3', 'v4']): globals()[v]()

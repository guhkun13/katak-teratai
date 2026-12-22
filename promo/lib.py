# shared helpers for the promo capture scripts
import os, sys, subprocess, time, json
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.environ.get('PROMO_RAW', os.path.join(HERE, '_raw'))
_peer = next(i for i, ln in enumerate(open(os.path.join(ROOT, 'index.html')), 1) if 'id="peerjs-lib"' in ln)
VT = f'window.__vtRealFrom={_peer};' + open(os.path.join(HERE, 'vtime.js')).read()
FPS = 30
ALL_OWN = None
def server(port):
    p = subprocess.Popen([sys.executable, '-m', 'http.server', str(port), '--bind', '127.0.0.1'], cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1); return p
OWN_ALL_JS = """(()=>{const ids=[];const C={c:['blue','pink','yellow','purple','orange','red','teal','brown','snow','night','galaxy'],
 h:['flower','cap','wizard','crown','party','beanie','beach','shroom','cowboy','candy','astro'],b:['bow','stripe','overall','cape','scarf','tutu','ring','jet'],
 a:['round','sun','star','stache','snorkel'],e:['bubble','star','heart','confetti','rainbow']};
 for(const t in C) for(const k of C[t]) ids.push(t+':'+k); if(!localStorage.getItem('katak-own')) localStorage.setItem('katak-own',JSON.stringify(ids));})();"""
def seed_js(eq=None, quest=None, own_all=False, extra=''):
    """init script run before the game: owned items, worn outfit, unlocked worlds, sound off"""
    s = "if(!sessionStorage.__seeded){sessionStorage.__seeded=1;localStorage.clear();localStorage.setItem('katak-muted','0');"
    s += OWN_ALL_JS
    if eq: s += f"localStorage.setItem('katak-eq',JSON.stringify({json.dumps(eq)}));"
    if quest is not None: s += f"localStorage.setItem('katak-quest','{quest}');"
    s += extra + "}"
    return s
HIDE_HINT = "addEventListener('DOMContentLoaded',()=>{const st=document.createElement('style');st.textContent='#hint{display:none!important}';document.head.appendChild(st);});"
class Shot:
    """frame-by-frame capture on the virtual clock"""
    def __init__(self, pg, name):
        self.pg, self.dir, self.n, self.log = pg, os.path.join(RAW, name), 0, []
        os.makedirs(self.dir, exist_ok=True)
        for f in os.listdir(self.dir): os.remove(os.path.join(self.dir, f))
    def freeze(self): self.pg.evaluate('window.__freeze()')
    def step(self): self.pg.evaluate(f'window.__step({1000 / FPS})')
    def snap(self, info=True):
        self.pg.screenshot(path=os.path.join(self.dir, f'{self.n:05d}.jpg'), type='jpeg', quality=93)
        if info:
            try: self.log.append(self.pg.evaluate('(()=>{const i=window.__katak.info();return {s:i.state,sc:i.score,lv:i.level}})()'))
            except Exception: self.log.append(None)
        self.n += 1
    def save_log(self): json.dump(self.log, open(os.path.join(self.dir, 'log.json'), 'w'))
class Bot:
    """jumps after a random wait; noise = child-like aim error"""
    def __init__(self, pg, noise=0.03, wait=(8, 16), rnd=None):
        import random
        self.pg, self.noise, self.wait, self.r = pg, noise, wait, rnd or random.Random(1)
        self.left = self.r.randint(*wait)
    def tick(self):
        st = self.pg.evaluate('window.__katak.info().state')
        if st != 'idle': return
        self.left -= 1
        if self.left <= 0:
            self.pg.evaluate(f'window.__katak.noisyJump({self.noise})' if self.noise else 'window.__katak.autoJump()')
            self.left = self.r.randint(*self.wait)

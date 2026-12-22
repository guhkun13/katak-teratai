import subprocess, sys, time
from playwright.sync_api import sync_playwright
ROOT = '/home/guhkun/work/mine/katak-teratai'
class Srv:
    def __init__(self, port):
        self.port = port
        self.p = subprocess.Popen([sys.executable, '-m', 'http.server', str(port), '--bind', '127.0.0.1'], cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        time.sleep(1)
    def stop(self): self.p.terminate(); self.p.wait(5)
    @property
    def url(self): return f'http://127.0.0.1:{self.port}/index.html'
res = []
def chk(n, c):
    res.append(bool(c)); print(('PASS' if c else 'FAIL'), n, flush=True)
def summary(): print('ALL' if all(res) else 'SOME FAILED', sum(res), '/', len(res))
def st(pg): return pg.evaluate('window.__katak.mp.state()')
def wait(pg, js, t=15):
    end = time.time() + t
    while time.time() < end:
        try:
            if pg.evaluate(js): return True
        except Exception: pass
        time.sleep(0.15)
    return False

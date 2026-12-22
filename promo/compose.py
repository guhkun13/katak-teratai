# builds the 4 promo videos from the captured frames + overlays + synthesized music
import os, sys, json, subprocess, math
import numpy as np
from PIL import Image
from lib import RAW, HERE
FPS, W, H = 30, 1080, 1920
OUTD = os.path.join(HERE, 'out'); os.makedirs(OUTD, exist_ok=True)
_ov = {}
def ov(name):
    if name not in _ov:
        im = Image.open(os.path.join(RAW, 'ov', name + '.png')).convert('RGBA')
        bb = im.getbbox() or (0, 0, 1, 1); _ov[name] = (im.crop(bb), bb)
    return _ov[name]
def frames(name): d = os.path.join(RAW, name); return [os.path.join(d, f) for f in sorted(os.listdir(d)) if f.endswith('.jpg')]
def log(name): return json.load(open(os.path.join(RAW, name, 'log.json')))
def load(p, size=(W, H)):
    im = Image.open(p).convert('RGB'); return im if im.size == size else im.resize(size, Image.LANCZOS)
class Seq:
    def __init__(self, name, start=0, speed=1.0): self.f, self.s, self.v = frames(name), start, speed
    def get(self, i): return load(self.f[min(len(self.f) - 1, self.s + int(i * self.v))])
class Grid:
    def __init__(self, names, start=0, speed=1.0): self.f, self.s, self.v = [frames(n) for n in names], start, speed
    def get(self, i):
        out = Image.new('RGB', (W, H), (255, 255, 255))
        for q, fl in enumerate(self.f):
            out.paste(load(fl[min(len(fl) - 1, self.s + int(i * self.v))], (534, 954)), (3 + (q % 2) * 543, 3 + (q // 2) * 963))
        return out
class Still:
    def __init__(self, path): self.im = Image.open(path).convert('RGB')
    def get(self, i):
        k = 1 + 0.0009 * i; w, h = int(W * k), int(H * k)
        return self.im.resize((w, h), Image.LANCZOS).crop(((w - W) // 2, (h - H) // 2, (w - W) // 2 + W, (h - H) // 2 + H))
def back_out(p): c = 1.9; p -= 1; return 1 + (c + 1) * p ** 3 + c * p ** 2
def put(base, name, t, t0, t1):
    if not (t0 <= t < t1): return
    im, bb = ov(name)
    a_in = min(1, (t - t0) / 0.22); a_out = min(1, (t1 - t) / 0.18); a = max(0, min(a_in, a_out))
    sc = 0.6 + 0.4 * back_out(a_in) if a_in < 1 else 1
    if sc != 1:
        w, h = max(1, int(im.width * sc)), max(1, int(im.height * sc)); im2 = im.resize((w, h), Image.BILINEAR)
    else: im2, w, h = im, im.width, im.height
    if a < 1: al = im2.getchannel('A').point(lambda v: int(v * a)); im2 = im2.copy(); im2.putalpha(al)
    cx, cy = (bb[0] + bb[2]) // 2, (bb[1] + bb[3]) // 2
    base.paste(im2, (cx - w // 2, cy - h // 2), im2)
def render(name, segs, music=True):
    """segs: list of (source, seconds, [(overlay, t0, t1), ...])"""
    total = sum(s[1] for s in segs); out = os.path.join(OUTD, name + '.mp4'); tmpv = out + '.v.mp4'
    pops = []; t_acc = 0
    for src, dur, ovs in segs:
        pops += [t_acc + o[1] for o in ovs if o[1] > 0.05]; t_acc += dur
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', tmpv], stdin=subprocess.PIPE)
    prev = None
    for si, (src, dur, ovs) in enumerate(segs):
        n = int(round(dur * FPS))
        for i in range(n):
            im = src.get(i)
            if prev is not None and i < 5: im = Image.blend(prev, im, (i + 1) / 6)    # short cross-fade
            t = i / FPS
            for o in ovs: put(im, o[0], t, o[1], o[2])
            ff.stdin.write(im.tobytes())
            last = im
        prev = last
    ff.stdin.close(); ff.wait()
    wav = out + '.wav'
    subprocess.run([sys.executable, os.path.join(HERE, 'music.py'), wav, f'{total:.2f}', ','.join(f'{p:.2f}' for p in pops)], check=True, stdout=subprocess.DEVNULL)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmpv, '-i', wav, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k',
                    '-ar', '44100', '-shortest', '-movflags', '+faststart', out], check=True)
    os.remove(tmpv); os.remove(wav); print('wrote', out, f'{total:.1f}s')
def best_window(name, secs, skip=0):
    """start frame of the window with the most air time and no falls/swims"""
    lg = log(name); n = int(secs * FPS); best, bs = skip, -1
    for s in range(skip, max(skip + 1, len(lg) - n)):
        w = lg[s:s + n]
        if any(x and x['s'] in ('fall', 'swim') for x in w): continue
        sc = sum(1 for x in w if x and x['s'] == 'air') + (5 if w[0] and w[0]['s'] == 'idle' else 0)
        if sc > bs: best, bs = s, sc
    return best

# cheerful royalty-free loop, synthesised: pluck arpeggios + marimba melody + bass + light drums
# usage: music.py out.wav seconds [pop_times_csv]
import sys, numpy as np, wave
SR = 44100
out, secs = sys.argv[1], float(sys.argv[2])
pops = [float(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 and sys.argv[3] else []
BPM = 118; beat = 60 / BPM; n = int(SR * (secs + 1))
mix = np.zeros(n); rng = np.random.default_rng(7)
def note(f): return 440 * 2 ** ((f - 69) / 12)
def add(sig, t, g=1.0):
    i = int(t * SR); j = min(n, i + len(sig))
    if i < n: mix[i:j] += sig[:j - i] * g
def pluck(freq, dur=0.5):
    N = int(SR / freq); buf = rng.uniform(-1, 1, N); out = np.zeros(int(SR * dur))
    for k in range(len(out)):
        out[k] = buf[k % N]; buf[k % N] = 0.996 * 0.5 * (buf[k % N] + buf[(k + 1) % N])
    return out
def marimba(freq, dur=0.45):
    t = np.arange(int(SR * dur)) / SR
    return (np.sin(2 * np.pi * freq * t) + 0.25 * np.sin(2 * np.pi * freq * 4 * t) * np.exp(-t * 30)) * np.exp(-t * 7)
def bass(freq, dur):
    t = np.arange(int(SR * dur)) / SR
    s = np.sign(np.sin(2 * np.pi * freq * t)) * 0.3 + np.sin(2 * np.pi * freq * t)
    return s * np.minimum(1, t * 80) * np.exp(-t * 3)
def kick():
    t = np.arange(int(SR * 0.25)) / SR; f = 110 * np.exp(-t * 18) + 45
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 14)
def noise(dur, decay, hp=True):
    s = rng.uniform(-1, 1, int(SR * dur))
    if hp: s = np.diff(s, prepend=0)
    return s * np.exp(-np.arange(len(s)) / SR * decay)
def pop():
    t = np.arange(int(SR * 0.12)) / SR; f = 500 + 1400 * (t / 0.12)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 30)
# C  G  Am  F  (midi roots)
prog = [(48, [60, 64, 67]), (43, [59, 62, 67]), (45, [57, 60, 64]), (41, [57, 60, 65])]
mel = [72, 74, 76, 79, 76, 74, 72, None, 74, 76, 79, 81, 79, 76, 74, None]   # 8ths over 2 bars
bars = int(secs / (beat * 4)) + 1
for bi in range(bars):
    root, ch = prog[bi % 4]; t0 = bi * beat * 4
    for q in range(4): add(bass(note(root), beat * 0.9), t0 + q * beat, 0.35)
    for e in range(8):
        add(pluck(note(ch[e % 3] + (12 if e % 4 == 3 else 0)), 0.45), t0 + e * beat / 2, 0.22)
        add(noise(0.05, 80), t0 + e * beat / 2, 0.05 if e % 2 else 0.08)
    for q in (0, 2): add(kick(), t0 + q * beat, 0.6)
    for q in (1, 3): add(noise(0.18, 22, hp=False), t0 + q * beat, 0.16)
    if bi >= 1:                                    # melody enters after the first bar
        for e in range(8):
            m = mel[(bi % 2) * 8 + e]
            if m: add(marimba(note(m + (0 if bi % 4 < 2 else -2 if m in (79, 81) else 0))), t0 + e * beat / 2, 0.22)
for t in pops: add(pop(), t, 0.35)
mix = mix[:int(SR * secs)]
fade = int(SR * 1.2); mix[-fade:] *= np.linspace(1, 0, fade); mix[:800] *= np.linspace(0, 1, 800)
mix = np.tanh(mix * 1.1); mix *= 0.85 / np.max(np.abs(mix))
st = np.stack([mix, np.roll(mix, 220) * 0.96], 1)
with wave.open(out, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype(np.int16).tobytes())
print('wrote', out)

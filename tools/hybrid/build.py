import sys, numpy as np, cv2, cairo, subprocess, soundfile as sf, math
sys.path.insert(0, '/home/claude/zig')
from common import Enc, text, W, H, FPS
SR = 48000
D = '/home/claude/sick/'
def load(n):
    im = cv2.imread(D + f'Boy_faking_fever_in_bed_{n}_2K.jpg')
    return im
K1, K2, K2o, K3, K3o = [load(n) for n in ['1a372757', '99be6252', '3162bcd7', '51b095e0', '293d4edf']]

def mouth_patch(base, opn):
    d = (np.abs(base.astype(int) - opn.astype(int)).max(2) > 40).astype(np.uint8)
    d = cv2.morphologyEx(d, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(d)
    big = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])
    m = (lab == big).astype(np.uint8)
    m = cv2.dilate(m, np.ones((41, 41), np.uint8)).astype(np.float32)
    m = cv2.GaussianBlur(m, (31, 31), 0)[..., None]
    return (base * (1 - m) + opn * m).astype(np.uint8)
K2o = mouth_patch(K2, K2o)
K3o = mouth_patch(K3, K3o)

def fit(im):  # scale to 1080 wide, crop to 1920
    s = W / im.shape[1]
    r = cv2.resize(im, (W, round(im.shape[0] * s)), interpolation=cv2.INTER_AREA)
    o = (r.shape[0] - H) // 2
    return r[o:o + H]
K1, K2, K2o, K3, K3o = [fit(x) for x in (K1, K2, K2o, K3, K3o)]

def kb(im, z, cx, cy):
    M = np.float32([[z, 0, cx * W * (1 - z)], [0, z, cy * H * (1 - z)]])
    return cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)

# ---- timeline
T = 11.8
G1, G2, S1 = 1.95, 4.85, 8.75
v = {k: sf.read(D + k + '.wav')[0] for k in ['g1', 'g2', 's1']}
starts = {'g1': G1, 'g2': G2, 's1': S1}
def env(k):
    a = v[k]; hop = SR // FPS
    r = np.array([np.sqrt(np.mean(a[i:i + hop] ** 2)) for i in range(0, len(a), hop)])
    return r / r.max()
E = {k: env(k) for k in v}
def talking(k, t):
    i = int((t - starts[k]) * FPS)
    if 0 <= i < len(E[k]):
        # open on loud frames, alternate to give flap rhythm
        return E[k][i] > 0.28 and not (i % 4 == 3)
    return False

def words(k, txt):
    dur = len(v[k]) / SR; ws = txt.split(); L = sum(len(w) + 2 for w in ws); out = []; t = starts[k] + 0.05
    for w in ws:
        d = (len(w) + 2) / L * (dur - 0.15); out.append((t, w)); t += d
    return out
CAP = [('g1', words('g1', 'Let me see that.'), (1, 1, 1)),
       ('g2', words('g2', "Two hundred and twelve? You're not sick. You're boiling water!"), (1, 1, 1)),
       ('s1', words('s1', 'So... no school?'), (1, 0.85, 0.1))]

def caption(c, t):
    for k, ws, col in CAP:
        end = starts[k] + len(v[k]) / SR + 0.25
        if not (starts[k] <= t < end): continue
        shown = [w for (tw, w) in ws if tw <= t]
        if not shown: return
        # show last up to 3 words in a chunk window
        idx = len(shown) - 1; chunk = idx // 3
        seg = [w for (_, w) in ws][chunk * 3:chunk * 3 + 3]
        n_vis = idx - chunk * 3 + 1
        s = ' '.join(seg[:n_vis]).upper()
        pop = min(1, (t - ws[idx][0]) * 12)
        size = 92 * (0.85 + 0.15 * pop)
        text(c, s, W / 2, 1560, size, col, stroke=16)

def thermo(c, t, tl):
    c.set_source_rgba(0, 0, 0, 0.6); c.rectangle(0, 0, W, H); c.fill()
    s = min(1, tl * 6); s = 1 - (1 - s) ** 3
    c.save(); c.translate(W / 2, H / 2 - 80); c.scale(s, s); c.rotate(-0.08)
    c.set_source_rgb(0.75, 0.75, 0.78); rr(c, 380, -22, 150, 44, 22); c.fill_preserve(); c.set_source_rgb(0,0,0); c.set_line_width(8); c.stroke()
    c.set_source_rgb(0.97, 0.97, 0.99); rr(c, -430, -120, 840, 240, 120); c.fill_preserve(); c.set_source_rgb(0, 0, 0); c.set_line_width(14); c.stroke()
    c.set_source_rgb(0.72, 0.87, 0.76); rr(c, -320, -85, 520, 170, 26); c.fill_preserve(); c.set_source_rgb(0, 0, 0); c.set_line_width(8); c.stroke()
    blink = (int(tl * 5) % 2 == 0) or tl > 0.9
    if blink: text(c, '212°F', -60, 52, 140, (0.85, 0.05, 0.05))
    c.restore()
def rr(c, x, y, w, h, r):
    c.new_sub_path(); c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2); c.close_path()

def frame(t):
    if t < 1.8:
        u = t / 1.8; img = kb(K1, 1 + 0.14 * u, 0.68, 0.6); over = 'hook'
    elif t < 3.35:
        u = (t - 1.8) / 1.55
        img = kb(K2o if talking('g1', t) else K2, 1.04 + 0.04 * u, 0.35, 0.4); over = None
    elif t < 4.75:
        img = kb(K2, 1.08, 0.35, 0.4); over = 'thermo'
    elif t < 8.55:
        u = (t - 4.75) / 3.8
        img = kb(K2o if talking('g2', t) else K2, 1.06 + 0.1 * u, 0.32, 0.36); over = None
    else:
        u = (t - 8.55) / (T - 8.55)
        img = kb(K3o if talking('s1', t) else K3, 1.05 + 0.08 * u, 0.82, 0.62); over = 'end' if t > 10.1 else None
    # punch-in shake on "boiling water"
    return img, over

enc = Enc(D + 'v.mp4')
for f in range(int(T * FPS)):
    t = f / FPS
    img, over = frame(t)
    if 7.0 < t < 7.4:
        dx = int(10 * math.sin(t * 90)); img = np.roll(img, dx, 1)
    bgra = cv2.cvtColor(img, cv2.COLOR_BGR2BGRA)
    np.copyto(np.ndarray((H, W, 4), np.uint8, enc.surf.get_data()), bgra)
    enc.surf.mark_dirty()
    c = enc.ctx()
    if over == 'hook':
        text(c, 'THE LAMP TRICK', W / 2, 250, 110, (1, 0.85, 0.1), stroke=18)
        text(c, 'to skip school...', W / 2, 360, 80, (1, 1, 1), stroke=14)
    if over == 'thermo':
        thermo(c, t, t - 3.35)
    caption(c, t)
    if over == 'end':
        a = min(1, (t - 10.1) * 5)
        c.set_source_rgba(0, 0, 0, 0.45 * a); c.rectangle(0, 120, W, 330); c.fill()
        text(c, 'Would YOUR grandma', W / 2, 260, 86, (1, 1, 1), stroke=14)
        text(c, 'fall for this?', W / 2, 375, 86, (1, 0.85, 0.1), stroke=14)
    enc.push()
enc.close()

# ---- audio
a = np.zeros(int(SR * T) + SR)
def add(t, s, g=1.0):
    i = int(t * SR); a[i:i + len(s)] += s * g
tt = lambda d: np.arange(int(SR * d)) / SR
def beep(f=2800, d=0.09): x = tt(d); return np.sin(2 * np.pi * f * x) * np.minimum(1, (d - x) * 200) * 0.35
def whoosh(d=0.35):
    n = np.random.default_rng(1).standard_normal(int(SR * d)); x = tt(d)
    e = np.sin(np.pi * x / d) ** 2
    b = np.convolve(n, np.ones(30) / 30, 'same'); return b * e * 0.6
def sizzle(d=1.2):
    n = np.random.default_rng(2).standard_normal(int(SR * d)); x = tt(d)
    hp = n - np.convolve(n, np.ones(8) / 8, 'same'); return hp * (0.5 + 0.5 * np.sin(2 * np.pi * 7 * x) ** 2) * np.minimum(1, x * 3) * np.minimum(1, (d - x) * 4) * 0.12
def whistle(d=0.9):
    x = tt(d); f = 1900 + 250 * np.minimum(1, x * 3)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * np.minimum(1, x * 6) * np.minimum(1, (d - x) * 6) * 0.13
def bonk():
    x = tt(0.35); f = 220 * np.exp(-x * 4); ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * np.exp(-x * 9) * 0.6
add(0.1, sizzle(1.6))
add(0.6, beep(2600)); add(1.0, beep(2600)); add(1.4, beep(2900))
for t0 in (1.72, 3.28, 4.68, 8.47): add(t0, whoosh())
for i in range(4): add(3.45 + i * 0.25, beep(3100, 0.12))
add(4.0, sizzle(0.7), 1.5)
add(G1, v['g1']); add(G2, v['g2']); add(S1, v['s1'])
add(8.0, whistle())
add(10.05, bonk())
a = a[:int(SR * T)]
a = np.tanh(a * 1.1) * 0.9
sf.write(D + 'a.wav', a, SR)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', D + 'v.mp4', '-i', D + 'a.wav', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest', D + 'FakingSick_test_tmp.mp4'], check=True)
import os; os.replace(D + 'FakingSick_test_tmp.mp4', D + 'StickLife_FakingSick_test.mp4')
print('done')

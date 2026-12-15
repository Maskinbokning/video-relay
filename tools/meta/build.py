import sys, math, subprocess, os, numpy as np, cv2, cairo, soundfile as sf
sys.path.insert(0, '/home/claude/zig')
from common import text
D = '/home/claude/meta/'; V = '/home/claude/meta/'
W, H, FPS, SR = 1080, 1920, 30, 24000
K = cv2.imread(D + 'k1.webp'); G = cv2.imread(D + 'gopen.webp'); S = cv2.imread(D + 'sopen.webp')

# grandma: elliptical feathered patch
m = np.zeros(K.shape[:2], np.float32)
cv2.ellipse(m, (366, 1043), (78, 88), 0, 0, 360, 1, -1)
m = cv2.GaussianBlur(m, (0, 0), 9)[..., None]
KG = (K * (1 - m) + G * m).astype(np.uint8)

# stick: only the mouth interior + its outline from S
x0, y0, x1, y1 = 690, 930, 880, 1115
box = S[y0:y1, x0:x1]
hsv = cv2.cvtColor(box, cv2.COLOR_BGR2HSV)
bb = box.astype(int)
dark = (hsv[..., 2] < 120)
red = (bb[..., 2] > 150) & (bb[..., 1] < 165) & (bb[..., 0] < 175)
mm0 = (dark | red).astype(np.uint8)
mm0 = cv2.morphologyEx(mm0, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
n, lab, st, _ = cv2.connectedComponentsWithStats(mm0)
c = lab[1030 - y0, 790 - x0]
if c == 0: c = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])
mm = (lab == c).astype(np.uint8)
cnts, _ = cv2.findContours(mm, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
mm = np.zeros_like(mm); cv2.drawContours(mm, cnts, -1, 1, -1)
mm = cv2.dilate(mm, np.ones((5, 5), np.uint8)).astype(np.float32)
mm = cv2.GaussianBlur(mm, (0, 0), 1.5)
ms = np.zeros(K.shape[:2], np.float32); ms[y0:y1, x0:x1] = mm; ms = ms[..., None]
KS = (K * (1 - ms) + S * ms).astype(np.uint8)
cv2.imwrite(D + 'chk_KS.png', cv2.resize(KS[900:1200, 600:900], None, fx=1.5, fy=1.5))
cv2.imwrite(D + 'chk_KG.png', cv2.resize(KG[900:1200, 220:520], None, fx=1.5, fy=1.5))

sc = W / K.shape[1]
fit = lambda im: cv2.resize(im, (W, H), interpolation=cv2.INTER_AREA)
K, KG, KS = fit(K), fit(KG), fit(KS)
P = lambda x, y: (x * sc, y * sc)
MOUTH = P(790, 1040); JAR = P(335, 1300); JARIN = [P(300, 1450), P(370, 1430)]

# ---- audio
TL = [('g1', 0.10), ('s1', 1.55), ('g2', 3.45)]
TEXT = {'g1': "WHO ATE MY COOKIES?!", 's1': "MM-MM! NOT ME!", 'g2': "HMM. AND THE OTHER ONE."}
T = 7.6; N = int(T * SR)
voice = {'g': np.zeros(N, np.float32), 's': np.zeros(N, np.float32)}; dur = {}
for n, t0 in TL:
    a, _ = sf.read(V + n + '.wav', dtype='float32')
    i = int(t0 * SR); voice[n[0]][i:i + len(a)] += a; dur[n] = len(a) / SR
rng = np.random.default_rng(7)
tt = lambda d: np.arange(int(SR * d)) / SR
sfx = np.zeros(N, np.float32)
def put(t0, s, g=1.0):
    i = int(t0 * SR); k = min(len(s), N - i); sfx[i:i + k] += (s[:k] * g).astype(np.float32)
def clink():
    x = tt(0.6); return sum(np.sin(2 * np.pi * f * x) * np.exp(-x * d) for f, d in ((2350, 9), (3520, 12), (4700, 16))) * 0.12
def pop():
    x = tt(0.12); return np.sin(2 * np.pi * 600 * x * (1 - x * 3)) * np.exp(-x * 30) * 0.5
def whoosh(d=0.4):
    nn = rng.standard_normal(int(SR * d)); x = tt(d); return np.convolve(nn, np.ones(25) / 25, 'same') * np.sin(np.pi * x / d) ** 2 * 0.5
def tap():
    x = tt(0.08); return rng.standard_normal(len(x)) * np.exp(-x * 60) * 0.22
for k in range(4): put(0.05 + k * 0.45, tap())
SHOT1, LAND1, SHOT2, LAND2 = 2.35, 2.90, 5.10, 5.65
for s_, l_ in ((SHOT1, LAND1), (SHOT2, LAND2)):
    put(s_ - 0.02, pop()); put(s_, whoosh()); put(l_, clink())
x = tt(0.7); put(5.9, np.sin(2 * np.pi * 220 * x * (1 - 0.35 * x)) * np.exp(-x * 4) * 0.25)
mixa = voice['g'] + voice['s'] + sfx; mixa = np.tanh(mixa * 1.1) * 0.9
sf.write(D + 'audio.wav', mixa, SR)
def env(xx):
    fr = SR // FPS; e = np.array([np.sqrt((xx[i * fr:(i + 1) * fr] ** 2).mean()) for i in range(int(T * FPS))])
    return e / (e.max() + 1e-6)
LIP = {k: env(voice[k]) for k in voice}

def ease(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)
def seg(t, a, b): return ease((t - a) / (b - a))
def cookie(c, x, y, r=36, rot=0, alpha=1):
    c.save(); c.translate(x, y); c.rotate(rot)
    c.arc(0, 0, r, 0, 2 * math.pi); c.set_source_rgba(0.86, 0.62, 0.32, alpha); c.fill_preserve()
    c.set_source_rgba(0.08, 0.06, 0.05, alpha); c.set_line_width(5); c.stroke()
    for a, b in ((-0.4, -0.3), (0.35, -0.15), (-0.1, 0.35), (0.4, 0.4), (-0.45, 0.2), (0.05, -0.05)):
        c.arc(a * r, b * r, r * 0.11, 0, 2 * math.pi); c.set_source_rgba(0.3, 0.17, 0.08, alpha); c.fill()
    c.restore()
def big(c, ws, shown, y, size=88, hl=True):
    c.select_font_face('Poppins', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    rows = [[]]
    for w in ws:
        if rows[-1] and c.text_extents(' '.join(rows[-1] + [w])).x_advance > 940: rows.append([w])
        else: rows[-1].append(w)
    k = 0
    for r in rows:
        xx = (W - c.text_extents(' '.join(r)).x_advance) / 2
        for w in r:
            if k < shown:
                cur = hl and (k == shown - 1); c.move_to(xx, y); c.text_path(w)
                c.set_source_rgb(0, 0, 0); c.set_line_width(15); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve()
                c.set_source_rgb(*((1, 0.85, 0.15) if cur else (1, 1, 1))); c.fill()
            xx += c.text_extents(w + ' ').x_advance; k += 1
        y += size * 1.12
def caption(c, t):
    for n, t0 in TL:
        if t0 - 0.05 <= t < t0 + dur[n] + 0.25:
            ws = TEXT[n].split(); L = [len(w) + 1 for w in ws]; tot = sum(L); shown = 0; acc = 0
            for i, l in enumerate(L):
                if t >= t0 + (acc / tot) * dur[n] * 0.95 - 0.05: shown = i + 1
                acc += l
            big(c, ws, shown, 170)

surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
buf = np.ndarray((H, W, 4), np.uint8, surf.get_data())
tmp = D + 'meta_tmp.mp4'
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', D + 'audio.wav',
                        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest', tmp], stdin=subprocess.PIPE)
for fi in range(int(T * FPS)):
    t = fi / FPS
    g = LIP['g'][fi] > 0.12 and fi % 4 != 3
    s = LIP['s'][fi] > 0.12 and fi % 4 != 3
    if 1.55 <= t < 1.95: s = False
    if SHOT1 - 0.05 < t < SHOT1 + 0.15 or SHOT2 - 0.05 < t < SHOT2 + 0.15: s = True
    img = KG if g else (KS if s else K)
    z = 1.0 + 0.03 * seg(t, 0, 2.2) + 0.04 * seg(t, 2.9, 3.2) - 0.04 * seg(t, 3.35, 3.6) + 0.04 * seg(t, 5.65, 5.95)
    cx, cy = W * 0.45, H * 0.6
    sh = rng.normal(0, 5, 2) if (LAND1 < t < LAND1 + 0.15 or LAND2 < t < LAND2 + 0.15) else (0, 0)
    M = np.float32([[z, 0, cx * (1 - z) + sh[0]], [0, z, cy * (1 - z) + sh[1]]])
    fr = cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    buf[..., :3] = fr; buf[..., 3] = 255; surf.mark_dirty()
    c = cairo.Context(surf)
    c.translate(M[0, 2], M[1, 2]); c.scale(z, z)
    injar = (t >= LAND1) + (t >= LAND2)
    for k in range(int(injar)):
        cookie(c, *JARIN[k], 36, k * 0.8, 0.9)
    for st_, ld in ((SHOT1, LAND1), (SHOT2, LAND2)):
        if st_ <= t < ld:
            u = (t - st_) / (ld - st_)
            x_ = MOUTH[0] + (JAR[0] - MOUTH[0]) * u; y_ = MOUTH[1] + (JAR[1] - MOUTH[1]) * u - 330 * math.sin(math.pi * u)
            cookie(c, x_, y_, 36, u * 9)
            for k in range(6):
                uu = max(0, u - 0.04 * (k + 1)); xx = MOUTH[0] + (JAR[0] - MOUTH[0]) * uu; yy = MOUTH[1] + (JAR[1] - MOUTH[1]) * uu - 330 * math.sin(math.pi * uu)
                c.arc(xx + rng.normal(0, 4), yy + rng.normal(0, 4), 6 - k * 0.7, 0, 2 * math.pi); c.set_source_rgba(0.55, 0.35, 0.15, 0.85 - k * 0.12); c.fill()
    c.identity_matrix(); caption(c, t)
    if t > 5.95:
        a = min(1, (t - 5.95) * 5)
        c.set_source_rgba(0, 0, 0, 0.5 * a); c.rectangle(0, 80, W, 300); c.fill()
        big(c, "TAG YOUR FAMILY'S".split(), 9, 200, 84, False)
        big(c, "COOKIE THIEF".split(), 9, 305, 96, True)
    surf.flush(); enc.stdin.write(bytes(surf.get_data()))
enc.stdin.close(); enc.wait()
os.replace(tmp, D + 'StickGrandma_cookies_META.mp4'); print('done')

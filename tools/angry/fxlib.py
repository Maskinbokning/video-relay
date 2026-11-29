"""Cinematic 2D toolkit for the facts channel: painted skies, clouds, jungle, silhouettes with rim light,
camera, captions, film look and audio. Frames are 1080x1920 RGB."""
import math, random, json, subprocess, wave, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance, ImageChops

W, H, FPS = 1080, 1920, 30
BOLD = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
BLACK = "/usr/share/fonts/truetype/google-fonts/Poppins-Black.ttf" if os.path.exists("/usr/share/fonts/truetype/google-fonts/Poppins-Black.ttf") else BOLD
_F = {}
def F(sz, black=False):
    k = (sz, black)
    if k not in _F: _F[k] = ImageFont.truetype(BLACK if black else BOLD, int(sz))
    return _F[k]

def lerp(a, b, t): return a + (b - a) * t
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(t): t = clamp(t); return t * t * (3 - 2 * t)
def eout(t): t = clamp(t); return 1 - (1 - t) ** 3
def seg(t, a, b): return ease((t - a) / (b - a)) if b > a else float(t >= b)
def lin(t, a, b): return clamp((t - a) / (b - a)) if b > a else float(t >= b)

# ------------------------------------------------------------------ painting
def vgrad(w, h, stops):
    """vertical gradient; stops = [(pos0..1, (r,g,b)), ...]"""
    ys = np.linspace(0, 1, h)[:, None]
    out = np.zeros((h, 1, 3))
    for c in range(3):
        out[:, 0, c] = np.interp(ys[:, 0], [s[0] for s in stops], [s[1][c] for s in stops])
    return Image.fromarray(np.repeat(out, w, axis=1).astype(np.uint8))

def radial(w, h, cx, cy, r, col, alpha=255):
    """RGBA soft radial light"""
    yy, xx = np.mgrid[0:h, 0:w]
    d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / r
    a = np.clip(1 - d, 0, 1) ** 2 * alpha
    im = np.zeros((h, w, 4), np.uint8); im[..., :3] = col; im[..., 3] = a.astype(np.uint8)
    return Image.fromarray(im, "RGBA")

def blob_sprite(w, h, col, n=14, seed=1, blur=10, light=None):
    """soft cloud / foliage blob made of ellipses (RGBA)"""
    rnd = random.Random(seed); im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i in range(n):
        m = blur * 2.5
        rx = rnd.uniform(0.14, 0.26) * w; ry = min(rx * rnd.uniform(0.6, 0.9), h * 0.3)
        cx = rnd.uniform(rx + m, w - rx - m); cy = rnd.uniform(h * 0.35 + m, h - ry - m)
        c = col if not light or rnd.random() > 0.35 else light
        d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=c + (255,))
    return im.filter(ImageFilter.GaussianBlur(blur)) if blur else im

def tree_sprite(w, h, dark, mid, light, seed=1):
    """rainforest tree: trunk + layered crown, painted (RGBA, made at 2x then downsampled)"""
    rnd = random.Random(seed); W2, H2 = w * 2, h * 2
    im = Image.new("RGBA", (W2, H2), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    tx = W2 * rnd.uniform(0.45, 0.55)
    d.polygon([(tx - 14, H2), (tx + 14, H2), (tx + 8, H2 * 0.35), (tx - 8, H2 * 0.35)], fill=(40, 30, 26, 255))
    for layer, col in ((0, dark), (1, mid), (2, light)):
        for i in range(9 - layer * 2):
            r = rnd.uniform(0.16, 0.26) * W2 * (1 - layer * 0.18)
            cx = rnd.uniform(r, W2 - r); cy = rnd.uniform(H2 * 0.08, H2 * 0.42) - layer * 12
            d.ellipse([cx - r, cy - r * 0.75, cx + r, cy + r * 0.75], fill=col + (255,))
    return im.resize((w, h), Image.LANCZOS)

def canopy_layer(w, h, cols, seed=1, count=26, top=0.0):
    rnd = random.Random(seed); im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    for i in range(count):
        tw = int(rnd.uniform(0.25, 0.45) * w); th = int(tw * rnd.uniform(1.1, 1.6))
        t = tree_sprite(tw, th, *cols, seed=seed * 100 + i)
        x = int(rnd.uniform(-tw * 0.3, w - tw * 0.7)); y = int(h * top + rnd.uniform(0, h * 0.25))
        im.alpha_composite(t, (x, y))
    d = ImageDraw.Draw(im); d.rectangle([0, int(h * top + h * 0.35), w, h], fill=cols[0] + (255,))
    return im

def grain(img, amount=10, seed=0):
    rnd = np.random.default_rng(seed)
    n = rnd.integers(-amount, amount + 1, (H // 2, W // 2, 1), dtype=np.int16)
    n = np.repeat(np.repeat(n, 2, 0), 2, 1)
    a = np.asarray(img, np.int16) + n
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

_VIG = None
def vignette(img, strength=0.55):
    global _VIG
    if _VIG is None:
        m = Image.new("L", (W // 4, H // 4), 0); d = ImageDraw.Draw(m)
        d.ellipse([-W // 10, -H // 14, W // 4 + W // 10, H // 4 + H // 14], fill=255)
        _VIG = m.filter(ImageFilter.GaussianBlur(50)).resize((W, H))
    dark = Image.new("RGB", (W, H), (0, 0, 0))
    return Image.composite(img, Image.blend(img, dark, strength), _VIG)

def cam(world, cx, cy, z, rot=0.0, shake=0.0, seed=0):
    """crop a W/z x H/z window of `world` centred on (cx, cy) and scale to the frame"""
    rnd = random.Random(seed)
    cw, ch = W / z, H / z
    cx += rnd.uniform(-shake, shake); cy += rnd.uniform(-shake, shake)
    x0 = clamp(cx - cw / 2, 0, world.width - cw); y0 = clamp(cy - ch / 2, 0, world.height - ch)
    out = world.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch))
    if rot: out = out.rotate(rot, Image.BICUBIC, expand=False, fillcolor=(0, 0, 0))
    return out

# ------------------------------------------------------------------ figures (silhouette + rim light)
def capsule(d, pts, w, col):
    d.line(pts, fill=col, width=int(w), joint="curve")
    for (x, y) in (pts[0], pts[-1]): d.ellipse([x - w / 2, y - w / 2, x + w / 2, y + w / 2], fill=col)

def figure(img, x, y, s=1.0, pose="stand", t=0.0, face=1, col=(22, 24, 30), rim=(255, 210, 150), hair="long",
           dress=(210, 200, 190), extra=None):
    """draws a person whose feet are at (x, y). s=1 -> ~420 px tall. Drawn at 2x on a patch for antialiasing."""
    extra = extra or {}
    P = 2; Wp, Hp = int(520 * s * P), int(560 * s * P)
    patch = Image.new("RGBA", (Wp, Hp), (0, 0, 0, 0)); d = ImageDraw.Draw(patch)
    ox, oy = Wp / 2, Hp - 40 * s * P
    k = s * P
    def p(px, py): return (ox + face * px * k, oy + py * k)
    ph = t * 5.5
    if pose == "walk":
        a1 = math.sin(ph) * 0.45; a2 = -a1; bob = abs(math.cos(ph)) * 6
    elif pose == "wade":
        a1 = math.sin(ph * 0.7) * 0.25; a2 = -a1; bob = abs(math.cos(ph * 0.7)) * 4
    else:
        a1 = a2 = 0.0; bob = 0
    hip = p(0, -205 + bob); neck = p(8, -345 + bob); head = p(14, -390 + bob)
    def leg(a, back):
        knee = (hip[0] + face * math.sin(a) * 105 * k, hip[1] + math.cos(a) * 105 * k)
        foot = (knee[0] + face * math.sin(a - 0.25 * (a > 0)) * 100 * k, knee[1] + 100 * k)
        return [hip, knee, foot]
    def arm(a):
        sh = neck; el = (sh[0] + face * math.sin(a) * 75 * k, sh[1] + math.cos(a) * 75 * k)
        hd = (el[0] + face * math.sin(a + 0.3) * 70 * k, el[1] + math.cos(a + 0.3) * 70 * k)
        return [sh, el, hd]
    if pose == "lie":
        hip = p(0, -40); neck = p(-150, -50); head = p(-200, -55)
        legs = [[hip, p(110, -30), p(220, -25)], [hip, p(100, -48), p(210, -40)]]
        arms = [[neck, p(-80, -20), p(-10, -18)], [neck, p(-110, -95), p(-60, -140)]] if extra.get("reach") else [[neck, p(-80, -20), p(-10, -18)], [neck, p(-90, -15), p(-20, -10)]]
    elif pose == "sit":
        hip = p(0, -70); neck = p(14, -210); head = p(22, -255)
        legs = [[hip, p(110, -75), p(150, 0)], [hip, p(100, -60), p(170, -5)]]
        arms = [[neck, p(40, -140), p(90, -100)], [neck, p(-20, -140), p(-40, -80)]]
    elif pose == "kneel":
        hip = p(0, -150); neck = p(25, -285); head = p(35, -330)
        legs = [[hip, p(60, -60), p(-10, -5)], [hip, p(90, -150), p(110, 0)]]
        arms = [[neck, p(80, -220), p(150, -200)], [neck, p(60, -200), p(120, -150)]]
    else:
        legs = [leg(a1, True), leg(a2, False)]
        aa = extra.get("arms")
        if aa == "binoculars": arms = [[neck, p(50, -300), p(58, -386)], [neck, p(64, -296), p(70, -382)]]
        elif aa == "point": arms = [[neck, p(90, -350), p(175, -395)], arm(-a1 * 0.8)]
        elif aa == "up": arms = [[neck, p(40, -420), p(60, -500)], [neck, p(-30, -420), p(-20, -500)]]
        elif pose == "wade": arms = [[neck, p(70, -300), p(130, -280)], [neck, p(-50, -300), p(-110, -270)]]
        else: arms = [arm(-a1 * 0.8), arm(-a2 * 0.8)]
    def body(c, off=(0, 0), grow=0):
        dd = lambda q: (q[0] + off[0], q[1] + off[1])
        for L in legs:
            capsule(d, [dd(L[0]), dd(L[1])], 34 * k + grow, c); capsule(d, [dd(L[1]), dd(L[2])], 26 * k + grow, c)
            fx_, fy_ = dd(L[2]); d.ellipse([fx_ - 6 * k, fy_ - 12 * k, fx_ + face * 34 * k + 6 * k * (face < 0) * 0, fy_ + 8 * k], fill=c) if face > 0 else d.ellipse([fx_ - 34 * k, fy_ - 12 * k, fx_ + 6 * k, fy_ + 8 * k], fill=c)
        nx, ny = dd(neck); hx_, hy_ = dd(hip)
        sh = 46 * k
        if pose == "lie":
            capsule(d, [dd(hip), dd(neck)], 70 * k + grow, c)
        elif dress is not None and hair in ("long", "bun"):
            d.polygon([(nx - sh, ny + 16 * k), (nx + sh, ny + 16 * k), (hx_ + 40 * k, hx_ * 0 + hy_ - 10 * k), (hx_ - 40 * k, hy_ - 10 * k)], fill=c)
            d.polygon([(hx_ - 40 * k, hy_ - 14 * k), (hx_ + 40 * k, hy_ - 14 * k), (hx_ + 78 * k, hy_ + 90 * k), (hx_ - 78 * k, hy_ + 90 * k)], fill=c)
            d.ellipse([nx - sh, ny, nx + sh, ny + 36 * k], fill=c)
        else:
            d.polygon([(nx - sh - 6 * k, ny + 16 * k), (nx + sh + 6 * k, ny + 16 * k), (hx_ + 38 * k, hy_ + 10 * k), (hx_ - 38 * k, hy_ + 10 * k)], fill=c)
            d.ellipse([nx - sh - 6 * k, ny, nx + sh + 6 * k, ny + 40 * k], fill=c)
        for A in arms:
            capsule(d, [dd(A[0]), dd(A[1])], 24 * k + grow, c); capsule(d, [dd(A[1]), dd(A[2])], 19 * k + grow, c)
            ax, ay = dd(A[2]); d.ellipse([ax - 13 * k, ay - 13 * k, ax + 13 * k, ay + 13 * k], fill=c)
        hx, hy = dd(head)
        capsule(d, [(nx, ny + 10 * k), (hx - face * 4 * k, hy + 20 * k)], 30 * k + grow, c)          # neck
        r = 38 * k + grow / 2
        d.ellipse([hx - r, hy - r * 1.1, hx + r, hy + r * 1.05], fill=c)                                  # skull
        d.polygon([(hx + face * r * 0.8, hy - 8 * k), (hx + face * (r + 14 * k), hy + 10 * k), (hx + face * r * 0.75, hy + 18 * k)], fill=c)   # nose
        d.ellipse([hx + face * r * 0.2 - 18 * k, hy + 14 * k, hx + face * r * 0.2 + 22 * k, hy + 44 * k], fill=c)        # jaw
        up = extra.get("hair_up", 0.0)
        if hair == "long":
            tip = (hx - face * 70 * k, hy + lerp(130, -170, up) * k)
            d.polygon([(hx - face * 40 * k, hy - 34 * k), (hx + face * 26 * k, hy - 46 * k), (hx - face * 6 * k, hy + 30 * k), tip, (hx - face * 58 * k, hy + 20 * k)], fill=c)
        elif hair == "hat":
            d.ellipse([hx - 74 * k, hy - 46 * k, hx + 74 * k, hy - 22 * k], fill=c); d.rounded_rectangle([hx - 38 * k, hy - 92 * k, hx + 38 * k, hy - 30 * k], radius=10 * k, fill=c)
        elif hair == "bun":
            d.ellipse([hx - face * 40 * k - 24 * k, hy - 66 * k, hx - face * 40 * k + 24 * k, hy - 18 * k], fill=c)
        if extra.get("arms") == "binoculars":
            bx_, by_ = hx + face * 46 * k, hy + 2 * k
            d.rounded_rectangle([bx_ - 22 * k, by_ - 18 * k, bx_ + 22 * k, by_ + 18 * k], radius=6 * k, fill=c)
    if rim: body(rim + (255,), off=(-face * 5 * k * -1, -4 * k))     # rim light: a lit copy slightly offset toward the light
    body(col + (255,))
    patch = patch.resize((Wp // P, Hp // P), Image.LANCZOS)
    img.alpha_composite(patch, (int(x - Wp / P / 2), int(y - (Hp - 40 * s * P) / P)))

# ------------------------------------------------------------------ text
def text_c(d, cx, y, s, sz, fill=(255, 255, 255), stroke=6, sf=(0, 0, 0), black=True):
    f = F(sz, black); w = d.textlength(s, font=f)
    d.text((cx - w / 2, y), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=sf)
    return w

def tag(img, x, y, s, t, t0, col=(255, 214, 64), sz=40):
    """pop-in label box"""
    if t < t0: return
    k = eout((t - t0) / 0.25)
    d = ImageDraw.Draw(img); f = F(sz, True); w = d.textlength(s, font=f)
    pad = 22; yy = y + (1 - k) * 30
    ov = Image.new("RGBA", img.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    od.rounded_rectangle([x - w / 2 - pad, yy - 10, x + w / 2 + pad, yy + sz * 1.35], radius=14, fill=(10, 10, 14, int(220 * k)))
    od.rectangle([x - w / 2 - pad, yy - 10, x - w / 2 - pad + 8, yy + sz * 1.35], fill=col + (int(255 * k),))
    img.alpha_composite(ov)
    d.text((x - w / 2, yy), s, font=f, fill=col + (int(255 * k),))

def captions(img, text, t0, t1, t, y=1250):
    """word-by-word highlighted narration caption"""
    d = ImageDraw.Draw(img); words = text.replace("...", "…").split(); n = len(words)
    k = int(n * clamp((t - t0) / max(0.3, (t1 - t0)))) + 1
    f = F(50, True); lines, cur = [], []
    for w_ in words:
        if d.textlength(" ".join(cur + [w_]), font=f) > 920: lines.append(cur); cur = [w_]
        else: cur.append(w_)
    lines.append(cur)
    # show the 2 lines that contain the current word
    idx = 0; spans = []
    for ln in lines: spans.append((idx, idx + len(ln))); idx += len(ln)
    li = 0
    for i, (a, b) in enumerate(spans):
        if a <= k - 1 < b: li = i
    start = (li // 2) * 2
    yy = y; idx = spans[start][0]
    for ln in lines[start:start + 2]:
        s = " ".join(ln); x = (W - d.textlength(s, font=f)) / 2
        for w_ in ln:
            col = (255, 255, 255) if idx < k else (205, 205, 215)
            if idx == k - 1: col = (255, 214, 64)
            d.text((x, yy), w_, font=f, fill=col, stroke_width=7, stroke_fill=(0, 0, 0)); x += d.textlength(w_ + " ", font=f); idx += 1
        yy += 68

# ------------------------------------------------------------------ audio
SR = 44100
class Snd:
    def __init__(self, dur, seed=1): self.a = np.zeros(int(dur * SR) + SR); self.r = np.random.default_rng(seed)
    def add(self, t0, sig, v=1.0):
        s = int(t0 * SR); e = min(len(self.a), s + len(sig))
        if s < len(self.a): self.a[s:e] += sig[:e - s] * v
    @staticmethod
    def T(d): return np.arange(int(d * SR)) / SR
    def tone(self, f, d, decay=3, f2=None, att=0.01):
        t = self.T(d); ff = f if f2 is None else np.linspace(f, f2, len(t))
        env = np.minimum(1, t / att) * np.exp(-decay * t)
        return np.sin(2 * np.pi * np.cumsum(ff) / SR) * env
    def noise(self, d, decay=3, att=0.01):
        t = self.T(d); return self.r.standard_normal(len(t)) * np.minimum(1, t / att) * np.exp(-decay * t)
    @staticmethod
    def lp(x, a):
        from scipy.signal import lfilter
        return lfilter([a], [1, a - 1], x)
    def thunder(self, t0, v=0.6):
        self.add(t0, self.lp(self.noise(3.0, 1.2, 0.02), 0.03) * 9, v); self.add(t0, self.noise(0.15, 25) * 0.6, v * 0.5)
    def whoosh(self, t0, d=1.0, v=0.3):
        n = self.noise(d, 0.5, d * 0.5); env = np.sin(np.linspace(0, np.pi, len(n))); self.add(t0, self.lp(n * env, 0.12) * 3, v)
    def impact(self, t0, v=0.7):
        self.add(t0, self.tone(48, 1.2, 3), v); self.add(t0, self.lp(self.noise(0.8, 5), 0.08) * 6, v * 0.7)
    def riser(self, t0, d=1.5, v=0.15):
        self.add(t0, self.tone(200, d, 0.1, 900, att=d * 0.8), v)
    def hit(self, t0, v=0.5):
        self.add(t0, self.tone(70, 1.4, 2.2), v); self.add(t0, self.tone(140, 0.9, 3), v * 0.4); self.add(t0, self.lp(self.noise(0.4, 8), 0.2) * 3, v * 0.4)
    def ding(self, t0, v=0.15): self.add(t0, self.tone(1318, 1.2, 2.5), v); self.add(t0, self.tone(1976, 0.9, 3.5), v * 0.5)
    def write(self, path):
        a = self.a / max(1e-6, np.max(np.abs(self.a))) * 0.9
        with wave.open(path, "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())

def pad(snd, t0, t1, notes, v=0.05):
    """slow cinematic pad chord between t0 and t1"""
    d = t1 - t0; t = Snd.T(d); env = np.minimum(1, t / 1.2) * np.minimum(1, (d - t) / 1.2)
    sig = sum(np.sin(2 * np.pi * f * t) + 0.4 * np.sin(2 * np.pi * f * 2.003 * t) for f in notes) / len(notes)
    snd.add(t0, sig * env, v)

def mix(voice, music, out, total):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", voice, "-i", music, "-filter_complex",
                    "[1:a]volume=0.55[m];[m][0:a]sidechaincompress=threshold=0.04:ratio=6:release=300[md];[0:a]apad[v];[v][md]amix=inputs=2:duration=longest:normalize=0,loudnorm=I=-14:TP=-1.5[o]",
                    "-map", "[o]", "-t", f"{total:.2f}", "-ar", "44100", out], check=True)

#!/usr/bin/env python3
"""TRUETT – animation test #1 (walk-in, look, signature, title). 1080x1920 @30."""
import cairo, math, random, sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hero
from hero import E, EBASE

W, H, FPS = 1080, 1920, 30
DUR = 15.5
GROUND = 1560
X_STOP = 560
CYC = 744.0          # world px per walk cycle (sc=1)
V0 = 0.87            # cycles / s
T_DEC = 2.5; D_DEC = 0.8
SHOTS = [(0.0, 4.6, "A"), (4.6, 8.0, "B"), (8.0, 11.6, "C"), (11.6, DUR, "D")]


def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def seg(t, a, b): return clamp((t - a) / (b - a))
def sm(x): x = clamp(x); return x * x * (3 - 2 * x)
def ease_out(x): x = clamp(x); return 1 - (1 - x) ** 3
def lerp(a, b, t): return a + (b - a) * t


# ---------------------------------------------------------------- walk
def phase_at(t):
    if t < T_DEC:
        return V0 * t
    tau = min(t - T_DEC, D_DEC)
    return V0 * T_DEC + V0 * (tau - tau * tau / (2 * D_DEC))


P_END = phase_at(99)
X0 = X_STOP - CYC * P_END


def walk_params(ph):
    th = 2 * math.pi * ph
    out = {}
    drops = []
    for k, o in (("a", 0.0), ("b", math.pi)):
        s, cth = math.sin(th + o), math.cos(th + o)
        thigh = 25 * s
        bend = 52 * max(0.0, cth) ** 1.6 + 5
        shin = thigh - bend
        fa = 0.0
        if cth > 0:
            fa = -0.45 * bend + 10 * s
        elif s < -0.3:
            fa = -18 * (-s - 0.3)
        out[k + "T"] = thigh; out[k + "S"] = shin; out[k + "FootA"] = fa
        drops.append(222 * math.cos(math.radians(thigh)) + 218 * math.cos(math.radians(shin)))
    s = math.sin(th)
    out["aU"] = -21 * s; out["aF"] = out["aU"] + 8 + 20 * max(0, -s)
    out["bU"] = 21 * s; out["bF"] = out["bU"] + 8 + 20 * max(0, s)
    out["hipy"] = 440 - max(drops)
    out["lean"] = 4
    out["tilt"] = -1.5 * math.cos(2 * th)
    return out


STAND_SIDE = dict(aT=0, aS=-2, bT=2, bS=0, aFootA=0, bFootA=0, aU=-4, aF=2, bU=3, bF=6, hipy=0, lean=1, tilt=0)


def blend(p, q, k):
    r = dict(p)
    for key, v in q.items():
        if key in p and isinstance(v, (int, float)):
            r[key] = lerp(p[key], v, k)
        else:
            r[key] = v if k > 0.5 else p.get(key, v)
    return r


def expr_lerp(a, b, k):
    A, B = E(a) if isinstance(a, str) else a, E(b) if isinstance(b, str) else b
    out = {}
    for key in EBASE:
        x, y = A[key], B[key]
        if isinstance(x, tuple):
            out[key] = tuple(lerp(x[i], y[i], k) for i in range(len(x)))
        elif isinstance(x, bool):
            out[key] = y if k > 0.5 else x
        else:
            out[key] = lerp(x, y, k)
    return out


def blink(ex, t, times):
    for b in times:
        k = seg(t, b, b + 0.16)
        if 0 < k < 1:
            v = math.sin(k * math.pi)
            ex = dict(ex); ex["lid"] = lerp(ex["lid"], 1.0, v)
    return ex


# ---------------------------------------------------------------- background
random.seed(11)
WINDOWS = []
for row in range(6):
    for col in range(5):
        x = -60 + col * 260 + random.uniform(-6, 6)
        y = 300 + row * 130
        if y > 950:
            continue
        lit = random.random() < 0.42
        WINDOWS.append((x, y, lit, random.random()))
SKY = [(x, random.uniform(80, 260)) for x in range(-900, 2200, 140)]
STEAM = [(random.uniform(0, 1), random.uniform(-30, 30), random.uniform(0.6, 1.4)) for _ in range(14)]
LAMP = (870, 760)


def draw_street(c, t, light_k=1.0):
    # sky
    g = cairo.LinearGradient(0, -400, 0, 900)
    g.add_color_stop_rgb(0, 0.05, 0.05, 0.12); g.add_color_stop_rgb(1, 0.16, 0.09, 0.18)
    c.set_source(g); c.rectangle(-2000, -2000, 6000, 4000); c.fill()
    # far skyline
    c.set_source_rgb(0.09, 0.07, 0.13)
    c.move_to(-1500, 900)
    for x, h in SKY:
        c.line_to(x, 300 - h); c.line_to(x + 110, 300 - h)
    c.line_to(2400, 900); c.close_path(); c.fill()
    for x, h in SKY[::2]:
        c.rectangle(x + 30, 330 - h, 10, 8); c.set_source_rgba(1, 0.8, 0.5, 0.25); c.fill()
    # building facade (brick)
    c.set_source_rgb(0.20, 0.12, 0.11); c.rectangle(-400, 220, 2000, 1400); c.fill()
    c.set_source_rgba(0, 0, 0, 0.18); c.set_line_width(2)
    for y in range(240, 1500, 28):
        c.move_to(-400, y); c.line_to(1600, y)
    c.stroke()
    c.set_line_width(1.6)
    for i, y in enumerate(range(240, 1500, 28)):
        off = 0 if i % 2 else 30
        for x in range(-400 + off, 1600, 60):
            c.move_to(x, y); c.line_to(x, y + 28)
    c.stroke()
    # cornice
    c.set_source_rgb(0.12, 0.08, 0.08); c.rectangle(-400, 210, 2000, 30); c.fill()
    # windows
    for x, y, lit, ph in WINDOWS:
        c.set_source_rgb(0.08, 0.06, 0.07); c.rectangle(x - 6, y - 6, 132, 102); c.fill()
        if lit:
            fl = 0.85 + 0.15 * math.sin(t * 2 + ph * 9) if ph > 0.85 else 1.0
            gg = cairo.LinearGradient(x, y, x, y + 90)
            gg.add_color_stop_rgb(0, 0.95 * fl, 0.70 * fl, 0.38 * fl); gg.add_color_stop_rgb(1, 0.70 * fl, 0.42 * fl, 0.22 * fl)
            c.set_source(gg)
        else:
            c.set_source_rgb(0.11, 0.10, 0.16)
        c.rectangle(x, y, 120, 90); c.fill()
        c.set_source_rgb(0.08, 0.06, 0.07); c.rectangle(x + 58, y, 4, 90); c.fill(); c.rectangle(x, y + 43, 120, 4); c.fill()
        c.set_source_rgb(0.30, 0.20, 0.17); c.rectangle(x - 10, y + 92, 140, 10); c.fill()
    # shop with shutter
    c.set_source_rgb(0.10, 0.08, 0.08); c.rectangle(60, 1040, 560, 470); c.fill()
    c.set_source_rgb(0.28, 0.28, 0.30); c.rectangle(80, 1110, 520, 400); c.fill()
    c.set_source_rgba(0, 0, 0, 0.35); c.set_line_width(2.5)
    for y in range(1118, 1510, 16):
        c.move_to(80, y); c.line_to(600, y)
    c.stroke()
    c.set_source_rgb(0.45, 0.09, 0.13); c.rectangle(60, 1040, 560, 62); c.fill()   # awning band
    c.set_source_rgba(1, 1, 1, 0.06)
    for x in range(60, 620, 40):
        c.rectangle(x, 1040, 20, 62)
    c.fill()
    # doorway right
    c.set_source_rgb(0.07, 0.05, 0.05); c.rectangle(1040, 1150, 170, 360); c.fill()
    c.set_source_rgb(0.93, 0.72, 0.35); c.rectangle(1070, 1120, 110, 18); c.fill()
    # sidewalk + curb + street
    c.set_source_rgb(0.26, 0.25, 0.27); c.rectangle(-2000, 1500, 6000, 150); c.fill()
    c.set_source_rgba(0, 0, 0, 0.25); c.set_line_width(2)
    for x in range(-600, 2000, 180):
        c.move_to(x, 1500); c.line_to(x - 40, 1650)
    c.stroke()
    c.set_source_rgb(0.36, 0.35, 0.37); c.rectangle(-2000, 1645, 6000, 22); c.fill()
    c.set_source_rgb(0.08, 0.08, 0.10); c.rectangle(-2000, 1667, 6000, 1500); c.fill()
    # wet reflection of lamp
    rg = cairo.RadialGradient(LAMP[0] - 80, 1900, 10, LAMP[0] - 80, 1900, 300)
    rg.add_color_stop_rgba(0, 1, 0.75, 0.4, 0.35 * light_k); rg.add_color_stop_rgba(1, 1, 0.75, 0.4, 0)
    c.set_source(rg); c.rectangle(-2000, 1667, 6000, 1500); c.fill()
    for i in range(6):
        y = 1720 + i * 60
        c.set_source_rgba(1, 0.8, 0.5, 0.10 * light_k); c.rectangle(LAMP[0] - 140 + 12 * math.sin(t * 3 + i), y, 120 - i * 12, 5); c.fill()
    # manhole steam (right side)
    for ph, dx, sp in STEAM:
        k = (t * 0.22 * sp + ph) % 1.0
        x = 1250 + dx + 40 * math.sin(k * 6 + ph * 10); y = 1700 - k * 700
        c.arc(x, y, 40 + 120 * k, 0, 6.3); c.set_source_rgba(0.8, 0.8, 0.9, 0.07 * (1 - k)); c.fill()
    # lamp post
    c.set_source_rgb(0.05, 0.05, 0.06)
    c.rectangle(LAMP[0] + 60, LAMP[1] - 10, 16, 1520 - LAMP[1]); c.fill()
    c.rectangle(LAMP[0] - 6, LAMP[1] - 14, 82, 10); c.fill()
    c.move_to(LAMP[0] - 40, LAMP[1] + 22); c.line_to(LAMP[0] + 30, LAMP[1] + 22); c.line_to(LAMP[0] + 16, LAMP[1] - 6)
    c.line_to(LAMP[0] - 26, LAMP[1] - 6); c.close_path(); c.fill()
    c.rectangle(LAMP[0] + 50, 1490, 36, 30); c.fill()
    c.set_source_rgb(1.0, 0.86, 0.6); c.rectangle(LAMP[0] - 34, LAMP[1] + 18, 58, 6); c.fill()


def draw_light(c, t, k=1.0):
    fl = 1.0 - 0.25 * (1 if (0.55 < t < 0.62 or 0.75 < t < 0.8) else 0)
    lx, ly = LAMP[0] - 5, LAMP[1] + 24
    g = cairo.LinearGradient(lx, ly, lx, 1700)
    g.add_color_stop_rgba(0, 1, 0.82, 0.55, 0.30 * k * fl); g.add_color_stop_rgba(1, 1, 0.82, 0.55, 0.04 * k * fl)
    c.move_to(lx - 30, ly); c.line_to(lx + 30, ly); c.line_to(lx + 380, 1640); c.line_to(lx - 430, 1640); c.close_path()
    c.set_source(g); c.fill()
    rg = cairo.RadialGradient(lx, 1600, 20, lx, 1600, 460)
    rg.add_color_stop_rgba(0, 1, 0.8, 0.5, 0.22 * k * fl); rg.add_color_stop_rgba(1, 1, 0.8, 0.5, 0)
    c.set_source(rg); c.arc(lx, 1600, 460, 0, 6.3); c.fill()
    hg = cairo.RadialGradient(lx, ly, 2, lx, ly, 90)
    hg.add_color_stop_rgba(0, 1, 0.9, 0.7, 0.85 * fl); hg.add_color_stop_rgba(1, 1, 0.9, 0.7, 0)
    c.set_source(hg); c.arc(lx, ly, 90, 0, 6.3); c.fill()


def blur_surface(src, amount):
    if amount <= 0.01:
        return src
    w, h = src.get_width(), src.get_height()
    f = 1.0 / (1.0 + amount * 7)
    sw, sh_ = max(1, int(w * f)), max(1, int(h * f))
    small = cairo.ImageSurface(cairo.FORMAT_ARGB32, sw, sh_); sc = cairo.Context(small)
    sc.scale(sw / w, sh_ / h); sc.set_source_surface(src, 0, 0); sc.get_source().set_filter(cairo.FILTER_GOOD); sc.paint()
    out = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); oc = cairo.Context(out)
    oc.scale(w / sw, h / sh_); oc.set_source_surface(small, 0, 0); oc.get_source().set_filter(cairo.FILTER_BILINEAR); oc.paint()
    return out


def world(c, z, cx, cy):
    c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-cx, -cy)


# ---------------------------------------------------------------- character state per time
def char_state(t, shot):
    if shot == "A":
        ph = phase_at(max(0, t - 0.0))
        p = walk_params(ph)
        k = sm(seg(t, T_DEC + 0.35, T_DEC + D_DEC + 0.25))
        p = blend(p, STAND_SIDE, k)
        x = X0 + CYC * ph
        # settle: small weight drop after stopping
        p["hipy"] += 6 * math.sin(seg(t, 3.0, 3.6) * math.pi)
        # look up at the lamp
        lk = sm(seg(t, 3.5, 3.9))
        p["tilt"] = p.get("tilt", 0) - 6 * lk
        ex = expr_lerp("neutral", dict(EBASE, look=(0.4, -0.6), lid=0.12, bl=(-2, 0)), lk)
        ex = blink(ex, t, [1.9, 4.15])
        return dict(view="side", x=x, ex=ex, **p)
    if shot == "B":
        tt = t - 4.6
        br = math.sin(tt * 2 * math.pi / 3.2)
        look = (lerp(0.6, -0.5, sm(seg(t, 6.3, 6.6))), lerp(0.05, 0.0, sm(seg(t, 6.3, 6.6))))
        tilt = lerp(2, -3, sm(seg(t, 6.25, 6.75))) + 1.2 * br
        ex = dict(E("neutral")); ex["look"] = look; ex["lid"] = 0.2
        ex = blink(ex, t, [5.2, 6.25, 7.6])
        p = dict(aU=-6 + 1.0 * br, aF=-2, bU=6, bF=4, hipy=2 * br, tilt=tilt, lean=0)
        return dict(view="q", x=X_STOP, ex=ex, **p)
    if shot == "C":
        k1 = sm(seg(t, 8.7, 9.05))      # brow
        k2 = sm(seg(t, 9.05, 9.6))      # half smile
        sig = dict(E("signature")); sig["look"] = (-0.5, 0.0)
        base = dict(E("neutral")); base["look"] = (-0.5, 0.0); base["lid"] = 0.2
        mid = expr_lerp(base, dict(base, br=sig["br"], bl=sig["bl"], lid=0.26), k1)
        ex = expr_lerp(mid, sig, k2)
        ex = blink(ex, t, [8.3, 10.85])
        br = math.sin((t - 8) * 2 * math.pi / 3.2)
        tilt = -3 - 2.5 * sm(seg(t, 8.9, 9.6)) + 0.8 * br
        p = dict(aU=-6, aF=-2, bU=6, bF=4, hipy=2 * br, tilt=tilt, lean=0)
        return dict(view="q", x=X_STOP, ex=ex, **p)
    return None


def camera(t, shot):
    if shot == "A":
        z = 0.98 + 0.05 * sm(seg(t, 0, 4.6))
        cx = 500 + 70 * sm(seg(t, 1.0, 3.6)); cy = 1090 - 20 * sm(seg(t, 2.5, 4.6))
        return z, cx, cy, 0.0
    if shot == "B":
        k = sm(seg(t, 4.6, 8.0))
        z = lerp(1.62, 1.75, k)
        cx = X_STOP + 40 + 5 * math.sin(t * 0.9); cy = lerp(930, 905, k) + 4 * math.sin(t * 1.3)
        return z, cx, cy, 0.55
    if shot == "C":
        k = sm(seg(t, 8.0, 11.6))
        z = lerp(3.0, 3.55, k)
        cx = X_STOP + 20 + 3 * math.sin(t * 1.1); cy = lerp(700, 690, k) + 3 * math.sin(t * 1.4)
        return z, cx, cy, 1.0
    return 1, 540, 960, 0


# ---------------------------------------------------------------- grain / vignette
GRAIN = []
random.seed(3)
for _ in range(4):
    gs = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960); gc = cairo.Context(gs)
    for _ in range(9000):
        v = random.random()
        gc.set_source_rgba(v, v, v, 0.06); gc.rectangle(random.randrange(540), random.randrange(960), 1, 1); gc.fill()
    GRAIN.append(gs)


def post(c, t, fr):
    vg = cairo.RadialGradient(W / 2, H * 0.45, H * 0.25, W / 2, H * 0.5, H * 0.78)
    vg.add_color_stop_rgba(0, 0, 0, 0, 0); vg.add_color_stop_rgba(1, 0, 0, 0, 0.62)
    c.set_source(vg); c.paint()
    c.save(); c.scale(2, 2); c.set_source_surface(GRAIN[fr % 4], 0, 0); c.paint(); c.restore()


# ---------------------------------------------------------------- title card
def font(c, size, bold=True):
    c.select_font_face("Inter", 0, 1 if bold else 0); c.set_font_size(size)


def spaced(c, x, y, txt, size, col, sp, alpha=1.0, bold=True, reveal=1.0):
    font(c, size, bold)
    w = sum(c.text_extents(ch).x_advance for ch in txt) + sp * (len(txt) - 1)
    cx = x - w / 2
    n = len(txt)
    for i, ch in enumerate(txt):
        a = clamp(reveal * (n + 2) - i) * alpha
        if a > 0:
            c.move_to(cx, y + (1 - a) * 30); c.set_source_rgba(*col, a); c.show_text(ch)
        cx += c.text_extents(ch).x_advance + sp


def title_card(c, t):
    k = t - 11.6
    g = cairo.RadialGradient(540, 1250, 50, 540, 1250, 1400)
    g.add_color_stop_rgb(0, 0.40, 0.07, 0.11); g.add_color_stop_rgb(0.5, 0.17, 0.04, 0.06); g.add_color_stop_rgb(1, 0.05, 0.03, 0.04)
    c.set_source(g); c.paint()
    # spotlight beam
    bg_ = cairo.LinearGradient(540, 0, 540, 1920); bg_.add_color_stop_rgba(0, 1, 0.9, 0.8, 0.12); bg_.add_color_stop_rgba(1, 1, 0.9, 0.8, 0)
    c.move_to(380, 0); c.line_to(700, 0); c.line_to(1000, 1920); c.line_to(80, 1920); c.close_path(); c.set_source(bg_); c.fill()
    # character bust rising in
    rise = ease_out(seg(k, 0.0, 0.9))
    br = math.sin(k * 2 * math.pi / 3.0)
    ex = dict(E("signature")); ex["look"] = (-0.45, 0.0)
    ex = blink(ex, t, [13.9])
    c.save()
    c.translate(0, (1 - rise) * 380)
    hero.figure(c, 520, 3330, sc=2.55, view="q", expr=ex, aU=-6, aF=-2, bU=6, bF=4, hipy=2 * br, tilt=-5 + br)
    c.restore()
    # bottom fade so the bust sits in the card
    fg = cairo.LinearGradient(0, 1500, 0, 1920); fg.add_color_stop_rgba(0, 0.05, 0.03, 0.04, 0); fg.add_color_stop_rgba(1, 0.05, 0.03, 0.04, 0.9)
    c.set_source(fg); c.rectangle(0, 1500, W, 420); c.fill()
    # text
    spaced(c, 540, 330, "TRUETT", 172, (0.97, 0.94, 0.89), 16, reveal=sm(seg(k, 0.35, 1.2)))
    lw = 420 * ease_out(seg(k, 1.0, 1.6))
    c.set_source_rgb(0.95, 0.76, 0.32); c.rectangle(540 - lw / 2, 372, lw, 6); c.fill()
    a = sm(seg(k, 1.4, 2.0))
    spaced(c, 540, 460, "“Say it plain.”", 60, (0.95, 0.76, 0.32), 0, alpha=a, bold=False)
    a2 = sm(seg(k, 2.1, 2.6))
    spaced(c, 540, 1800, "AN ORIGINAL ANIMATED SERIES  ·  COMING SOON", 28, (0.88, 0.83, 0.78), 3, alpha=a2)
    # fade from black at the cut
    fb = 1 - sm(seg(k, 0, 0.35))
    if fb > 0:
        c.set_source_rgba(0, 0, 0, fb); c.paint()
    fo = sm(seg(t, DUR - 0.5, DUR))
    if fo > 0:
        c.set_source_rgba(0, 0, 0, fo); c.paint()


# ---------------------------------------------------------------- frame
def frame(t, fr):
    shot = next(s for a, b, s in SHOTS if a <= t < b) if t < DUR else "D"
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    if shot == "D":
        title_card(c, t)
        post(c, t, fr)
        return s
    z, cx, cy, blur = camera(t, shot)
    bgs = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); bc = cairo.Context(bgs)
    bc.save(); world(bc, z, cx, cy); draw_street(bc, t); bc.restore()
    bgs = blur_surface(bgs, blur * 1.2)
    c.set_source_surface(bgs, 0, 0); c.paint()
    st = char_state(t, shot)
    c.save(); world(c, z, cx, cy)
    # contact shadow
    c.save(); c.translate(st["x"] + 20, GROUND + 2); c.scale(150, 16); c.arc(0, 0, 1, 0, 6.3); c.restore()
    c.set_source_rgba(0, 0, 0, 0.35); c.fill()
    kw = {k: v for k, v in st.items() if k not in ("x", "ex")}
    hero.figure(c, st["x"], GROUND, sc=1.0, expr=st["ex"], **kw)
    # warm light wash over the character near the lamp
    draw_light(c, t, 1.0 if shot == "A" else 0.6)
    c.restore()
    # cool rim / grade
    c.set_source_rgba(0.1, 0.05, 0.2, 0.10); c.paint()
    if shot == "A":
        fi = 1 - sm(seg(t, 0, 0.6))
        if fi > 0:
            c.set_source_rgba(0, 0, 0, fi); c.paint()
    post(c, t, fr)
    return s


def main():
    import numpy as np
    out = sys.argv[1] if len(sys.argv) > 1 else "out/truett_test_v.mp4"
    tmp = out + ".tmp.mp4"
    n = int(DUR * FPS)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17",
                          "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for i in range(n):
        s = frame(i / FPS, i)
        p.stdin.write(bytes(s.get_data()))
    p.stdin.close(); rc = p.wait()
    if rc == 0:
        os.replace(tmp, out)
    print("rc", rc)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "stills":
        for t in [float(x) for x in sys.argv[2:]]:
            frame(t, 0).write_to_png(f"out/tt_{t:05.2f}.png")
    else:
        main()
